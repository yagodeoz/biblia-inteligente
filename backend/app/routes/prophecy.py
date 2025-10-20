"""
Rutas para explorar profecías bíblicas (temáticas, sin fechas).
Usa IA GRATUITA (Ollama) por defecto.
"""
from fastapi import APIRouter, Query, HTTPException
from ..services.ia_service import ia_service
from ..services.free_ia_service import free_ia_service
from ..services.bible_service import bible_service
from ..models.types import ProphecyResponse
import os

router = APIRouter()

USE_FREE_IA = os.getenv("USE_FREE_IA", "true").lower() == "true"


@router.get("/", response_model=ProphecyResponse, tags=["prophecy"])
async def explore_prophecy(
    topic: str = Query(..., min_length=3, description="Tema profético a explorar")
):
    """
    Explora un tema profético de manera responsable.
    
    IMPORTANTE: No establece fechas ni afirma cumplimientos específicos.
    Presenta diferentes posturas interpretativas.
    
    Ejemplos de temas:
    - israel
    - segunda-venida
    - mil-años
    - restauracion
    - nueva-jerusalen
    
    Ejemplo: GET /prophecy?topic=israel
    """
    # Buscar pasajes proféticos relacionados
    prophetic_verses_results = bible_service.search_substring(topic, limit=5)
    prophetic_verses = [
        {
            "book": v.book,
            "chapter": v.chapter,
            "verse": v.verse,
            "text": v.text
        }
        for v in prophetic_verses_results
    ]
    
    # Genera el análisis profético con IA (gratis por defecto)
    if USE_FREE_IA:
        prophecy_data = await free_ia_service.prophecy_mapping(
            topic=topic,
            related_verses=prophetic_verses,
            scripture_name="Biblia RVR1909"
        )
    else:
        prophecy_data = await ia_service.prophecy_mapping(topic)
    
    return ProphecyResponse(
        topic=prophecy_data.get("topic", topic),
        explanation=prophecy_data.get("explanation", ""),
        passages=prophecy_data.get("passages", []),
        interpretations=prophecy_data.get("interpretations", []),
        disclaimer=prophecy_data.get(
            "disclaimer",
            "Las interpretaciones proféticas varían entre tradiciones cristianas. Este contenido es informativo y no dogmático."
        )
    )


@router.get("/topics", tags=["prophecy"])
async def get_prophecy_topics():
    """
    Obtiene una lista de temas proféticos sugeridos.
    """
    topics = [
        {
            "topic": "israel",
            "title": "Israel en la Profecía",
            "description": "El papel de Israel en el plan profético de Dios"
        },
        {
            "topic": "segunda-venida",
            "title": "La Segunda Venida de Cristo",
            "description": "Promesas sobre el regreso del Mesías"
        },
        {
            "topic": "reino-de-dios",
            "title": "El Reino de Dios",
            "description": "Profecías sobre el reino mesiánico"
        },
        {
            "topic": "restauracion",
            "title": "La Restauración de Todas las Cosas",
            "description": "Profecías de restauración y renovación"
        },
        {
            "topic": "nueva-jerusalen",
            "title": "La Nueva Jerusalén",
            "description": "La ciudad celestial en Apocalipsis 21-22"
        },
        {
            "topic": "juicio-final",
            "title": "El Juicio Final",
            "description": "Profecías sobre el juicio de Dios"
        },
        {
            "topic": "resurreccion",
            "title": "La Resurrección",
            "description": "Profecías sobre la resurrección de los muertos"
        },
        {
            "topic": "setenta-semanas",
            "title": "Las 70 Semanas de Daniel",
            "description": "La profecía de Daniel 9:24-27"
        }
    ]
    
    return {"topics": topics}


