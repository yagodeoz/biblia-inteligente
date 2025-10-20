#!/usr/bin/env python3
"""
Script ETL para generar JSON de la Biblia RVR1909 desde USFX.

Genera:
- backend/app/data/bible_rvr1909.json (todo en un archivo)
- backend/app/data/bible_split/{OSIS}.json (por libro)

Uso:
    1. Coloca spaRV1909.usfx.xml en scripts/input/
    2. Ejecuta: python scripts/prepare_data.py
"""

import os
import json
import re
import sys
from pathlib import Path
from lxml import etree

# ---- Configuración ----
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "backend" / "app" / "data"
INPUT_DIR = Path(__file__).resolve().parent / "input"
USFX_LOCAL = INPUT_DIR / "spaRV1909.usfx.xml"

# Mapa completo OSIS
OSIS_CANON = {
    # Pentateuco
    "Genesis": "Gen",
    "Exodus": "Exod",
    "Leviticus": "Lev",
    "Numbers": "Num",
    "Deuteronomy": "Deut",
    # Históricos
    "Joshua": "Josh",
    "Judges": "Judg",
    "Ruth": "Ruth",
    "1Samuel": "1Sam",
    "2Samuel": "2Sam",
    "1Kings": "1Kgs",
    "2Kings": "2Kgs",
    "1Chronicles": "1Chr",
    "2Chronicles": "2Chr",
    "Ezra": "Ezra",
    "Nehemiah": "Neh",
    "Esther": "Esth",
    # Poéticos
    "Job": "Job",
    "Psalms": "Ps",
    "Proverbs": "Prov",
    "Ecclesiastes": "Eccl",
    "SongOfSongs": "Song",
    "Song": "Song",
    # Profetas Mayores
    "Isaiah": "Isa",
    "Jeremiah": "Jer",
    "Lamentations": "Lam",
    "Ezekiel": "Ezek",
    "Daniel": "Dan",
    # Profetas Menores
    "Hosea": "Hos",
    "Joel": "Joel",
    "Amos": "Amos",
    "Obadiah": "Obad",
    "Jonah": "Jonah",
    "Micah": "Mic",
    "Nahum": "Nah",
    "Habakkuk": "Hab",
    "Zephaniah": "Zeph",
    "Haggai": "Hag",
    "Zechariah": "Zech",
    "Malachi": "Mal",
    # Nuevo Testamento
    "Matthew": "Matt",
    "Mark": "Mark",
    "Luke": "Luke",
    "John": "John",
    "Acts": "Acts",
    "Romans": "Rom",
    "1Corinthians": "1Cor",
    "2Corinthians": "2Cor",
    "Galatians": "Gal",
    "Ephesians": "Eph",
    "Philippians": "Phil",
    "Colossians": "Col",
    "1Thessalonians": "1Thess",
    "2Thessalonians": "2Thess",
    "1Timothy": "1Tim",
    "2Timothy": "2Tim",
    "Titus": "Titus",
    "Philemon": "Phlm",
    "Hebrews": "Heb",
    "James": "Jas",
    "1Peter": "1Pet",
    "2Peter": "2Pet",
    "1John": "1John",
    "2John": "2John",
    "3John": "3John",
    "Jude": "Jude",
    "Revelation": "Rev",
}

ES_NAMES = {
    "Gen": "Génesis",
    "Exod": "Éxodo",
    "Lev": "Levítico",
    "Num": "Números",
    "Deut": "Deuteronomio",
    "Josh": "Josué",
    "Judg": "Jueces",
    "Ruth": "Rut",
    "1Sam": "1 Samuel",
    "2Sam": "2 Samuel",
    "1Kgs": "1 Reyes",
    "2Kgs": "2 Reyes",
    "1Chr": "1 Crónicas",
    "2Chr": "2 Crónicas",
    "Ezra": "Esdras",
    "Neh": "Nehemías",
    "Esth": "Ester",
    "Job": "Job",
    "Ps": "Salmos",
    "Prov": "Proverbios",
    "Eccl": "Eclesiastés",
    "Song": "Cantares",
    "Isa": "Isaías",
    "Jer": "Jeremías",
    "Lam": "Lamentaciones",
    "Ezek": "Ezequiel",
    "Dan": "Daniel",
    "Hos": "Oseas",
    "Joel": "Joel",
    "Amos": "Amós",
    "Obad": "Abdías",
    "Jonah": "Jonás",
    "Mic": "Miqueas",
    "Nah": "Nahúm",
    "Hab": "Habacuc",
    "Zeph": "Sofonías",
    "Hag": "Hageo",
    "Zech": "Zacarías",
    "Mal": "Malaquías",
    "Matt": "Mateo",
    "Mark": "Marcos",
    "Luke": "Lucas",
    "John": "Juan",
    "Acts": "Hechos",
    "Rom": "Romanos",
    "1Cor": "1 Corintios",
    "2Cor": "2 Corintios",
    "Gal": "Gálatas",
    "Eph": "Efesios",
    "Phil": "Filipenses",
    "Col": "Colosenses",
    "1Thess": "1 Tesalonicenses",
    "2Thess": "2 Tesalonicenses",
    "1Tim": "1 Timoteo",
    "2Tim": "2 Timoteo",
    "Titus": "Tito",
    "Phlm": "Filemón",
    "Heb": "Hebreos",
    "Jas": "Santiago",
    "1Pet": "1 Pedro",
    "2Pet": "2 Pedro",
    "1John": "1 Juan",
    "2John": "2 Juan",
    "3John": "3 Juan",
    "Jude": "Judas",
    "Rev": "Apocalipsis",
}


def ensure_inputs():
    """Asegura que existan los directorios necesarios."""
    INPUT_DIR.mkdir(parents=True, exist_ok=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    
    if not USFX_LOCAL.exists():
        print("❌ No se encontró spaRV1909.usfx.xml en scripts/input/")
        print("\nOpciones:")
        print("1. Descarga el archivo USFX de la Biblia RVR1909")
        print("2. Colócalo en: scripts/input/spaRV1909.usfx.xml")
        print("3. Vuelve a ejecutar este script")
        print("\n💡 Fuentes públicas de dominio:")
        print("   - https://ebible.org/")
        print("   - https://github.com/BibleNLP/ebible")
        sys.exit(1)


def normalize_space(t: str) -> str:
    """Normaliza espacios en blanco en el texto."""
    t = re.sub(r"\s+", " ", t.replace("\n", " ")).strip()
    return t


def parse_usfx(path: Path):
    """
    Parsea un archivo USFX y extrae los versículos.
    
    Returns:
        tuple: (full_dict, per_book_dict)
    """
    print(f"📖 Parseando {path.name}...")
    
    root = etree.parse(str(path)).getroot()
    cur_book_osis = None
    cur_chapter = None
    full = {}  # {"Gen.1.1": {"book":"Génesis","chapter":1,"verse":1,"text":"..."}}
    per_book = {}  # {"Gen": {"1":{"1":"texto",...}, ...}}

    for el in root.iter():
        tag = el.tag.split('}')[-1]
        
        if tag == "book":
            # Intenta obtener el código del libro
            code = el.get("id") or el.get("code") or el.get("name")
            if code in OSIS_CANON:
                cur_book_osis = OSIS_CANON[code]
                per_book.setdefault(cur_book_osis, {})
                print(f"  📚 Procesando {ES_NAMES.get(cur_book_osis, cur_book_osis)}...")
            else:
                # Algunos USFX traen códigos alternos; ignora extras
                cur_book_osis = None
        
        elif tag == "c":
            # Capítulo
            if cur_book_osis:
                try:
                    cur_chapter = int(el.get("id"))
                    per_book[cur_book_osis].setdefault(str(cur_chapter), {})
                except (ValueError, TypeError):
                    pass
        
        elif tag == "v":
            # Versículo
            if cur_book_osis and cur_chapter:
                try:
                    v = int(el.get("id"))
                    text = normalize_space("".join(el.itertext()))
                    
                    if text:  # Solo guarda si hay texto
                        osis = f"{cur_book_osis}.{cur_chapter}.{v}"
                        full[osis] = {
                            "book": ES_NAMES.get(cur_book_osis, cur_book_osis),
                            "chapter": cur_chapter,
                            "verse": v,
                            "text": text
                        }
                        per_book[cur_book_osis][str(cur_chapter)][str(v)] = text
                except (ValueError, TypeError):
                    pass
    
    print(f"✅ Parseados {len(full)} versículos de {len(per_book)} libros")
    return full, per_book


def write_outputs(full: dict, per_book: dict):
    """
    Escribe los archivos JSON de salida.
    """
    # Archivo completo
    out_full = DATA_DIR / "bible_rvr1909.json"
    print(f"💾 Escribiendo {out_full}...")
    with out_full.open("w", encoding="utf-8") as f:
        json.dump(full, f, ensure_ascii=False, indent=2)
    
    # Archivos por libro
    split_dir = DATA_DIR / "bible_split"
    split_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"💾 Escribiendo archivos individuales en {split_dir}/...")
    for book, chapters in per_book.items():
        book_file = split_dir / f"{book}.json"
        with book_file.open("w", encoding="utf-8") as f:
            json.dump(
                {
                    "book": ES_NAMES.get(book, book),
                    "chapters": chapters
                },
                f,
                ensure_ascii=False,
                indent=2
            )
    
    print(f"\n✅ ¡Listo! Datos generados:")
    print(f"   📄 {out_full}")
    print(f"   📁 {split_dir}/ ({len(per_book)} archivos)")
    print(f"\n🚀 Ahora puedes ejecutar el backend:")
    print(f"   cd backend")
    print(f"   uvicorn app.main:app --reload --port 8000")


def main():
    """Función principal."""
    print("=" * 60)
    print("📖 GENERADOR DE DATOS - BIBLIA RVR1909")
    print("=" * 60)
    print()
    
    ensure_inputs()
    full, per_book = parse_usfx(USFX_LOCAL)
    
    if not full:
        print("⚠️  No se encontraron versículos. Verifica el archivo USFX.")
        sys.exit(1)
    
    write_outputs(full, per_book)
    print()
    print("=" * 60)


if __name__ == "__main__":
    main()


