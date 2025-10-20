"""
Rutas para explorar misterios y temas profundos de la Biblia.
Usa IA GRATUITA (Ollama) por defecto.
"""
from fastapi import APIRouter, Query, HTTPException
from ..services.ia_service import ia_service
from ..services.free_ia_service import free_ia_service
from ..services.bible_service import bible_service
from ..models.types import MysteryResponse
import os

router = APIRouter()

USE_FREE_IA = os.getenv("USE_FREE_IA", "true").lower() == "true"


@router.get("/", response_model=MysteryResponse, tags=["mystery"])
async def explore_mystery(
    theme: str = Query(..., min_length=3, description="Tema o misterio a explorar")
):
    """
    Explora un misterio o tema profundo de la Biblia.
    
    Ejemplos de temas:
    - fiestas-judias
    - el-tabernaculo
    - numeros-biblicos
    - tipos-de-cristo
    - pactos-biblicos
    - apocalipsis-simbolos
    
    Ejemplo: GET /mystery?theme=fiestas-judias
    """
    # Buscar versículos relacionados con el tema
    related_verses_results = bible_service.search_substring(theme, limit=5)
    related_verses = [
        {
            "book": v.book,
            "chapter": v.chapter,
            "verse": v.verse,
            "text": v.text
        }
        for v in related_verses_results
    ]
    
    # Genera la explicación con IA (gratis por defecto)
    if USE_FREE_IA:
        mystery_data = await free_ia_service.explain_mystery(
            theme=theme,
            related_verses=related_verses,
            scripture_name="Biblia RVR1909"
        )
    else:
        mystery_data = await ia_service.explain_mystery(theme)
    
    return MysteryResponse(
        theme=mystery_data.get("theme", theme),
        explanation=mystery_data.get("explanation", ""),
        passages=mystery_data.get("passages", []),
        interpretations=mystery_data.get("interpretations")
    )


@router.get("/suggestions", tags=["mystery"])
async def get_mystery_suggestions():
    """
    Obtiene una lista de temas de misterios sugeridos para explorar.
    """
    suggestions = [
        {
            "theme": "fiestas-judias",
            "title": "Las Fiestas de Israel",
            "description": "El significado profético de las siete fiestas de Levítico 23"
        },
        {
            "theme": "el-tabernaculo",
            "title": "El Tabernáculo de Moisés",
            "description": "Simbolismo y tipología del tabernáculo en el desierto"
        },
        {
            "theme": "numeros-biblicos",
            "title": "Números en la Biblia",
            "description": "Significado de números como 7, 12, 40 en la Escritura"
        },
        {
            "theme": "nombres-de-dios",
            "title": "Los Nombres de Dios",
            "description": "Elohim, Yahweh, Adonai y otros nombres divinos"
        },
        {
            "theme": "tipos-de-cristo",
            "title": "Tipos de Cristo en el AT",
            "description": "Personas y eventos que prefiguran a Cristo"
        },
        {
            "theme": "pactos-biblicos",
            "title": "Los Pactos de Dios",
            "description": "Desde Adán hasta el Nuevo Pacto"
        },
        {
            "theme": "apocalipsis-simbolos",
            "title": "Símbolos del Apocalipsis",
            "description": "Interpretación de las imágenes en Apocalipsis"
        },
        {
            "theme": "el-mesias-prometido",
            "title": "El Mesías Prometido",
            "description": "Profecías mesiánicas en el Antiguo Testamento"
        }
    ]
    
    return {"suggestions": suggestions}


