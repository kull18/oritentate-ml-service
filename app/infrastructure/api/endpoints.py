from fastapi import APIRouter, Depends
from app.infrastructure.api.schemas import (
    BuildVectorRequest, BuildVectorResponse,
    CareerCompatibilityRequest, CareerCompatibilityResponse,
    ClusterStudentRequest, ClusterStudentResponse
)
from app.application.ports.inputs import (
    BuildStudentVectorUseCase,
    CalculateCompatibilityUseCase,
    ClusterStudentUseCase
)
from app.dependencies import (
    get_build_student_vector_use_case,
    get_calculate_compatibility_use_case,
    get_cluster_student_use_case
)

router = APIRouter(prefix="/ai/ml", tags=["Machine Learning"])

@router.post("/build-student-vector", response_model=BuildVectorResponse)
def build_student_vector(
    request: BuildVectorRequest,
    use_case: BuildStudentVectorUseCase = Depends(get_build_student_vector_use_case)
) -> BuildVectorResponse:
    """
    Construye el vector vocacional normalizado RIASEC del estudiante
    basándose en la combinación de su perfil cualitativo e intereses
    y los puntajes cuantitativos de minijuegos completados.
    """
    # Se pasa la estructura request a la firma del caso de uso. Pydantic hace casting implícito ya que
    # BuildVectorRequest tiene los mismos atributos que StudentInputData.
    riasec_vector = use_case.execute(request)
    return BuildVectorResponse(riasec_vector=riasec_vector)


@router.post("/career-compatibility", response_model=CareerCompatibilityResponse)
def career_compatibility(
    request: CareerCompatibilityRequest,
    use_case: CalculateCompatibilityUseCase = Depends(get_calculate_compatibility_use_case)
) -> CareerCompatibilityResponse:
    """
    Calcula la compatibilidad o afinidad vocacional (similitud de coseno)
    entre el vector del estudiante y el vector ideal de una carrera.
    """
    percentage = use_case.execute(request.student_vector, request.career_vector)
    return CareerCompatibilityResponse(compatibility_percentage=percentage)


@router.post("/cluster-student", response_model=ClusterStudentResponse)
def cluster_student(
    request: ClusterStudentRequest,
    use_case: ClusterStudentUseCase = Depends(get_cluster_student_use_case)
) -> ClusterStudentResponse:
    """
    Asigna al estudiante a un clúster de perfiles vocacionales afines
    utilizando el modelo K-Means persistido.
    """
    cluster_id = use_case.execute(request.student_vector)
    return ClusterStudentResponse(cluster_id=cluster_id)
