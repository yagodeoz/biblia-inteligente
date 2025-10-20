"""
Modelos Pydantic para la API.
"""
from pydantic import BaseModel, Field
from typing import Optional


class Verse(BaseModel):
    """Modelo de un versículo bíblico."""
    book: str = Field(..., description="Nombre del libro en español")
    chapter: int = Field(..., description="Número del capítulo")
    verse: int = Field(..., description="Número del versículo")
    text: str = Field(..., description="Texto del versículo")
    osis_id: Optional[str] = Field(None, description="ID OSIS completo (e.g., Gen.1.1)")
    testament: Optional[str] = Field(None, description="AT o NT")


class SearchResult(BaseModel):
    """Resultado de búsqueda."""
    osis_id: str
    book: str
    chapter: int
    verse: int
    text: str
    testament: str
    relevance: Optional[float] = None


class SermonRequest(BaseModel):
    """Solicitud para generar una prédica."""
    topic: str = Field(..., description="Tema de la prédica")
    max_verses: Optional[int] = Field(7, description="Número máximo de versículos a incluir")


class SermonPoint(BaseModel):
    """Punto de una prédica."""
    title: str
    content: str
    verses: list[str] = []


class SermonResponse(BaseModel):
    """Respuesta con una prédica generada."""
    title: str
    topic: str
    introduction: str
    points: list[SermonPoint]
    application: str
    closing_prayer: str
    verses_used: list[Verse]


class MysteryResponse(BaseModel):
    """Respuesta sobre un misterio bíblico."""
    theme: str
    explanation: str
    passages: list[str]
    interpretations: Optional[str] = None


class ProphecyResponse(BaseModel):
    """Respuesta sobre profecías."""
    topic: str
    explanation: str
    passages: list[str]
    interpretations: list[str]
    disclaimer: str = "Las interpretaciones proféticas varían entre tradiciones cristianas. Este contenido es informativo y no dogmático."


