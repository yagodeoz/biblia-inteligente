"""
Rutas para búsqueda en la Biblia.
"""
from fastapi import APIRouter, Query, HTTPException
from typing import Optional
from ..services.bible_service import bible_service
from ..models.types import SearchResult

router = APIRouter()


@router.get("/", response_model=list[SearchResult], tags=["search"])
async def search_verses(
    q: str = Query(..., min_length=2, description="Término de búsqueda"),
    limit: Optional[int] = Query(default=100, ge=1, le=500, description="Número máximo de resultados")
):
    """
    Busca versículos que contengan el término especificado.
    
    Ejemplo: /search?q=amor&limit=50
    """
    if not q or len(q) < 2:
        raise HTTPException(
            status_code=400,
            detail="La búsqueda debe tener al menos 2 caracteres"
        )
    
    results = bible_service.search_substring(q, limit)
    
    return results


@router.get("/topics", response_model=list[SearchResult], tags=["search"])
async def search_topics(
    topic: str = Query(..., min_length=2, description="Tema a buscar"),
    limit: Optional[int] = Query(default=100, ge=1, le=500, description="Número máximo de resultados")
):
    """
    Busca versículos relacionados con un tema.
    En el MVP es un alias de búsqueda por texto.
    
    Ejemplo: /search/topics?topic=fe&limit=30
    """
    results = bible_service.search_topics(topic, limit)
    
    return results


