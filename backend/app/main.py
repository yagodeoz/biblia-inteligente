"""
Aplicación principal FastAPI - Biblia Inteligente API
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import bible, search, sermon, mystery, prophecy
from .services.bible_service import bible_service

app = FastAPI(
    title="Biblia Inteligente API",
    description="API para consultar la Biblia RVR1909 con capacidades de IA para prédicas, misterios y profecías",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configuración de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "http://localhost:8080"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def startup_event():
    """Carga la Biblia al iniciar la aplicación."""
    print("🚀 Iniciando Biblia Inteligente API...")
    bible_service.load_bible()
    print("✅ API lista para recibir peticiones")


@app.get("/", tags=["root"])
async def root():
    """Endpoint raíz con información de la API."""
    return {
        "message": "Biblia Inteligente API",
        "version": "1.0.0",
        "endpoints": {
            "docs": "/docs",
            "bible": "/bible",
            "search": "/search",
            "sermon": "/sermon",
            "mystery": "/mystery",
            "prophecy": "/prophecy"
        },
        "status": "operational" if bible_service.loaded else "waiting_for_data"
    }


@app.get("/health", tags=["root"])
async def health_check():
    """Verifica el estado de la API."""
    return {
        "status": "healthy",
        "bible_loaded": bible_service.loaded,
        "books_count": len(bible_service.books_data) if bible_service.books_data else 0,
        "verses_count": len(bible_service.bible_data) if bible_service.bible_data else 0
    }


# Incluir routers
app.include_router(bible.router, prefix="/bible", tags=["bible"])
app.include_router(search.router, prefix="/search", tags=["search"])
app.include_router(sermon.router, prefix="/sermon", tags=["sermon"])
app.include_router(mystery.router, prefix="/mystery", tags=["mystery"])
app.include_router(prophecy.router, prefix="/prophecy", tags=["prophecy"])


