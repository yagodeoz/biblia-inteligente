"""
Rutas para generación de prédicas con IA.
Usa IA GRATUITA (Ollama) por defecto.
"""
from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from ..services.bible_service import bible_service
from ..services.ia_service import ia_service
from ..services.free_ia_service import free_ia_service
from ..models.types import SermonResponse, Verse, SermonPoint
import os

router = APIRouter()

# Determinar qué servicio de IA usar
USE_FREE_IA = os.getenv("USE_FREE_IA", "true").lower() == "true"


@router.post("/", response_model=SermonResponse, tags=["sermon"])
async def generate_sermon(
    topic: str = Query(..., min_length=3, description="Tema de la prédica"),
    max_verses: Optional[int] = Query(default=7, ge=3, le=15, description="Número máximo de versículos")
):
    """
    Genera una prédica basada en un tema.
    
    La IA buscará versículos relevantes y generará:
    - Título
    - Introducción
    - 3 puntos principales
    - Aplicación práctica
    - Oración final
    
    Ejemplo: POST /sermon?topic=fe&max_verses=5
    """
    # Busca versículos relevantes al tema
    search_results = bible_service.search_topics(topic, limit=max_verses)
    
    if not search_results:
        raise HTTPException(
            status_code=404,
            detail=f"No se encontraron versículos relacionados con '{topic}'"
        )
    
    # Convierte a formato de diccionario para la IA
    verses_for_ia = [
        {
            "book": v.book,
            "chapter": v.chapter,
            "verse": v.verse,
            "text": v.text,
            "osis_id": v.osis_id
        }
        for v in search_results[:max_verses]
    ]
    
    # Genera la prédica con IA (gratis por defecto)
    if USE_FREE_IA:
        sermon_data = await free_ia_service.generate_sermon_from_verses(
            topic=topic,
            verses=verses_for_ia,
            scripture_name="Biblia RVR1909"
        )
    else:
        sermon_data = await ia_service.generate_sermon(topic, verses_for_ia)
    
    # Prepara los versículos usados
    verses_used = []
    for v in search_results[:max_verses]:
        verses_used.append(Verse(
            book=v.book,
            chapter=v.chapter,
            verse=v.verse,
            text=v.text,
            osis_id=v.osis_id,
            testament=v.testament
        ))
    
    # Construye la respuesta
    points = []
    for point_data in sermon_data.get("points", []):
        points.append(SermonPoint(
            title=point_data.get("title", ""),
            content=point_data.get("content", ""),
            verses=point_data.get("verses", [])
        ))
    
    return SermonResponse(
        title=sermon_data.get("title", f"Prédica sobre {topic}"),
        topic=topic,
        introduction=sermon_data.get("introduction", ""),
        points=points,
        application=sermon_data.get("application", ""),
        closing_prayer=sermon_data.get("closing_prayer", ""),
        verses_used=verses_used
    )


