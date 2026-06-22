from fastapi import FastAPI
from app.core.config import settings
from app.infrastructure.api.endpoints import router as ml_router

# Instanciar aplicación FastAPI
app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    docs_url=f"{settings.API_V1_STR}/docs",
    redoc_url=f"{settings.API_V1_STR}/redoc"
)

# Registrar el router de endpoints de Machine Learning
app.include_router(ml_router, prefix=settings.API_V1_STR)

@app.get("/")
def read_root() -> dict[str, str]:
    """
    Ruta raíz para verificar la disponibilidad y salud del servicio.
    """
    return {
        "status": "online",
        "message": "Bienvenido al microservicio de Machine Learning & Recomendación de Oriéntate+",
        "docs": f"{settings.API_V1_STR}/docs",
        "environment": settings.ENV
    }
