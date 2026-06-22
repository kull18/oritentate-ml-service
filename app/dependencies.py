from app.application.ports.inputs import (
    BuildStudentVectorUseCase,
    CalculateCompatibilityUseCase,
    ClusterStudentUseCase
)
from app.application.services.student_vector_service import StudentVectorService
from app.application.services.compatibility_service import CompatibilityService
from app.application.services.clustering_service import ClusteringService
from app.infrastructure.adapters.joblib_model_persister import JoblibModelPersister

# 1. Instanciación de adaptadores de salida (infraestructura)
model_persister = JoblibModelPersister()

# 2. Instanciación de servicios de aplicación (Casos de uso)
student_vector_service = StudentVectorService()
compatibility_service = CompatibilityService()
clustering_service = ClusteringService(model_persister=model_persister)

# 3. Proveedores de dependencias para los endpoints de FastAPI (puertos de entrada)
def get_build_student_vector_use_case() -> BuildStudentVectorUseCase:
    return student_vector_service

def get_calculate_compatibility_use_case() -> CalculateCompatibilityUseCase:
    return compatibility_service

def get_cluster_student_use_case() -> ClusterStudentUseCase:
    return clustering_service
