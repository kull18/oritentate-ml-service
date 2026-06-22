from abc import ABC, abstractmethod
from app.domain.models import StudentInputData, RiasecVector

class BuildStudentVectorUseCase(ABC):
    """
    Puerto de entrada para el caso de uso de construcción del vector vocacional del estudiante.
    """
    @abstractmethod
    def execute(self, data: StudentInputData) -> RiasecVector:
        """
        Calcula y normaliza el perfil RIASEC a partir de respuestas del perfil e intereses.
        """
        pass


class CalculateCompatibilityUseCase(ABC):
    """
    Puerto de entrada para calcular la afinidad entre el perfil del estudiante y una carrera.
    """
    @abstractmethod
    def execute(self, student_vector: RiasecVector, career_vector: RiasecVector) -> float:
        """
        Retorna el porcentaje de compatibilidad (de 0.0 a 100.0) usando similitud de coseno.
        """
        pass


class ClusterStudentUseCase(ABC):
    """
    Puerto de entrada para clasificar a un estudiante dentro de un clúster vocacional.
    """
    @abstractmethod
    def execute(self, student_vector: RiasecVector) -> int:
        """
        Retorna el ID del clúster asignado para el vector RIASEC proporcionado.
        """
        pass
