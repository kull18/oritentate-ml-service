from pydantic import BaseModel, Field
from app.domain.models import StudentProfile, MinigameScore, RiasecVector

class BuildVectorRequest(BaseModel):
    """
    Estructura de la petición para construir el vector vocacional.
    """
    profile: StudentProfile = Field(..., description="Perfil declarativo del estudiante (intereses y áreas preferidas)")
    minigames: list[MinigameScore] = Field(default_factory=list, description="Listado de minijuegos con sus puntuaciones RIASEC obtenidas")


class BuildVectorResponse(BaseModel):
    """
    Estructura de la respuesta con el vector vocacional construido.
    """
    riasec_vector: RiasecVector = Field(..., description="Vector de intereses vocacionales normalizado resultante")


class CareerCompatibilityRequest(BaseModel):
    """
    Estructura de la petición para calcular compatibilidad con una carrera.
    """
    student_vector: RiasecVector = Field(..., description="Vector vocacional del estudiante")
    career_vector: RiasecVector = Field(..., description="Vector del perfil de la carrera")


class CareerCompatibilityResponse(BaseModel):
    """
    Estructura de la respuesta con el porcentaje de compatibilidad.
    """
    compatibility_percentage: float = Field(..., ge=0.0, le=100.0, description="Porcentaje de afinidad entre el alumno y la carrera (0.0 a 100.0)")


class ClusterStudentRequest(BaseModel):
    """
    Estructura de la petición para clasificar al estudiante en un clúster.
    """
    student_vector: RiasecVector = Field(..., description="Vector vocacional del estudiante")


class ClusterStudentResponse(BaseModel):
    """
    Estructura de la respuesta con el clúster asignado.
    """
    cluster_id: int = Field(..., description="Identificador numérico del clúster asignado por el modelo K-Means")
