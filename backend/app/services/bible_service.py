"""
Servicio para cargar y consultar la Biblia.
"""
import json
import os
from pathlib import Path
from typing import Optional
from ..utils.canon import OSIS_TO_ES, TESTAMENT_MAP, normalize_book_name
from ..models.types import Verse, SearchResult


class BibleService:
    def __init__(self):
        self.bible_data: dict = {}
        self.books_data: dict = {}
        self.loaded = False
        self.data_dir = Path(__file__).resolve().parents[1] / "data"

    def load_bible(self):
        """
        Carga la Biblia en memoria.
        Prioriza bible_split/*.json para mejor performance.
        """
        split_dir = self.data_dir / "bible_split"
        full_file = self.data_dir / "bible_rvr1909.json"

        # Intenta cargar desde bible_split primero
        if split_dir.exists() and any(split_dir.glob("*.json")):
            print("📖 Cargando Biblia desde bible_split/...")
            for book_file in split_dir.glob("*.json"):
                osis = book_file.stem
                with open(book_file, "r", encoding="utf-8") as f:
                    self.books_data[osis] = json.load(f)
            print(f"✅ Cargados {len(self.books_data)} libros desde bible_split/")
            self.loaded = True
        # Si no, intenta cargar el archivo completo
        elif full_file.exists():
            print("📖 Cargando Biblia desde bible_rvr1909.json...")
            with open(full_file, "r", encoding="utf-8") as f:
                self.bible_data = json.load(f)
            print(f"✅ Cargados {len(self.bible_data)} versículos")
            self.loaded = True
        else:
            print("⚠️  No se encontró data/bible_rvr1909.json ni data/bible_split/")
            print("   Ejecuta scripts/prepare_data.py primero para generar los datos.")
            self.loaded = False

    def get_verse(self, osis_id: str) -> Optional[Verse]:
        """
        Obtiene un versículo por su ID OSIS (e.g., 'Gen.1.1').
        """
        if not self.loaded:
            return None

        # Si tenemos el archivo completo
        if self.bible_data:
            verse_data = self.bible_data.get(osis_id)
            if verse_data:
                testament = TESTAMENT_MAP.get(osis_id.split(".")[0])
                return Verse(
                    book=verse_data["book"],
                    chapter=verse_data["chapter"],
                    verse=verse_data["verse"],
                    text=verse_data["text"],
                    osis_id=osis_id,
                    testament=testament
                )

        # Si tenemos libros separados
        if self.books_data:
            parts = osis_id.split(".")
            if len(parts) == 3:
                book_osis, chapter, verse = parts
                if book_osis in self.books_data:
                    book_data = self.books_data[book_osis]
                    if chapter in book_data.get("chapters", {}):
                        if verse in book_data["chapters"][chapter]:
                            text = book_data["chapters"][chapter][verse]
                            testament = TESTAMENT_MAP.get(book_osis)
                            return Verse(
                                book=book_data.get("book", OSIS_TO_ES.get(book_osis, book_osis)),
                                chapter=int(chapter),
                                verse=int(verse),
                                text=text,
                                osis_id=osis_id,
                                testament=testament
                            )
        return None

    def get_verse_by_reference(self, book: str, chapter: int, verse: int) -> Optional[Verse]:
        """
        Obtiene un versículo por libro, capítulo y versículo.
        """
        osis = normalize_book_name(book)
        if not osis:
            return None
        osis_id = f"{osis}.{chapter}.{verse}"
        return self.get_verse(osis_id)

    def search_substring(self, query: str, limit: int = 100) -> list[SearchResult]:
        """
        Búsqueda simple por substring en el texto de los versículos.
        """
        if not self.loaded or not query:
            return []

        results = []
        query_lower = query.lower()

        # Buscar en bible_data completo
        if self.bible_data:
            for osis_id, verse_data in self.bible_data.items():
                if query_lower in verse_data["text"].lower():
                    book_osis = osis_id.split(".")[0]
                    testament = TESTAMENT_MAP.get(book_osis, "")
                    results.append(SearchResult(
                        osis_id=osis_id,
                        book=verse_data["book"],
                        chapter=verse_data["chapter"],
                        verse=verse_data["verse"],
                        text=verse_data["text"],
                        testament=testament
                    ))
                    if len(results) >= limit:
                        break

        # Buscar en books_data separados
        elif self.books_data:
            for book_osis, book_data in self.books_data.items():
                for chapter, verses in book_data.get("chapters", {}).items():
                    for verse, text in verses.items():
                        if query_lower in text.lower():
                            osis_id = f"{book_osis}.{chapter}.{verse}"
                            testament = TESTAMENT_MAP.get(book_osis, "")
                            results.append(SearchResult(
                                osis_id=osis_id,
                                book=book_data.get("book", OSIS_TO_ES.get(book_osis, book_osis)),
                                chapter=int(chapter),
                                verse=int(verse),
                                text=text,
                                testament=testament
                            ))
                            if len(results) >= limit:
                                break
                    if len(results) >= limit:
                        break
                if len(results) >= limit:
                    break

        return results

    def search_topics(self, query: str, limit: int = 100) -> list[SearchResult]:
        """
        Búsqueda por tópicos (alias de substring en MVP).
        En el futuro, esto podría usar embeddings semánticos.
        """
        return self.search_substring(query, limit)

    def get_random_verses(self, count: int = 5) -> list[Verse]:
        """
        Obtiene versículos aleatorios para sugerencias.
        """
        import random
        
        if not self.loaded:
            return []

        results = []
        
        if self.bible_data:
            osis_ids = list(self.bible_data.keys())
            selected = random.sample(osis_ids, min(count, len(osis_ids)))
            for osis_id in selected:
                verse = self.get_verse(osis_id)
                if verse:
                    results.append(verse)
        
        elif self.books_data:
            all_verses = []
            for book_osis, book_data in self.books_data.items():
                for chapter, verses in book_data.get("chapters", {}).items():
                    for verse in verses.keys():
                        all_verses.append(f"{book_osis}.{chapter}.{verse}")
            
            if all_verses:
                selected = random.sample(all_verses, min(count, len(all_verses)))
                for osis_id in selected:
                    verse = self.get_verse(osis_id)
                    if verse:
                        results.append(verse)
        
        return results


# Instancia global del servicio
bible_service = BibleService()


