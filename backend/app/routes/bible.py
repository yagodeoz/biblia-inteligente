"""
Rutas para consultar versículos de la Biblia.
"""
from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from ..services.bible_service import bible_service
from ..models.types import Verse

router = APIRouter()


@router.get("/books", tags=["bible"])
async def list_books():
    """Lista todos los libros disponibles de la Biblia."""
    from ..utils.canon import OSIS_BOOKS
    return {"books": OSIS_BOOKS}


@router.get("/{book}/{chapter}/{verse}", response_model=Verse, tags=["bible"])
async def get_verse(book: str, chapter: int, verse: int):
    """
    Obtiene un versículo específico por libro, capítulo y versículo.
    
    Ejemplos:
    - /bible/genesis/1/1
    - /bible/juan/3/16
    - /bible/salmos/23/1
    """
    result = bible_service.get_verse_by_reference(book, chapter, verse)
    
    if not result:
        raise HTTPException(
            status_code=404,
            detail=f"No se encontró {book} {chapter}:{verse}"
        )
    
    return result


@router.get("/verse/{osis_id}", response_model=Verse, tags=["bible"])
async def get_verse_by_osis(osis_id: str):
    """
    Obtiene un versículo por su ID OSIS.
    
    Ejemplo: /bible/verse/Gen.1.1
    """
    result = bible_service.get_verse(osis_id)
    
    if not result:
        raise HTTPException(
            status_code=404,
            detail=f"No se encontró el versículo {osis_id}"
        )
    
    return result


@router.get("/random", response_model=list[Verse], tags=["bible"])
async def get_random_verses(count: Optional[int] = Query(default=5, ge=1, le=20)):
    """
    Obtiene versículos aleatorios para inspiración.
    """
    return bible_service.get_random_verses(count)


