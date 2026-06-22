from app.application.ports.inputs import BuildStudentVectorUseCase
from app.domain.models import StudentInputData, RiasecVector
from app.domain.builder import VocationalVectorBuilder

class StudentVectorService(BuildStudentVectorUseCase):
    """
    Servicio de aplicación encargado de coordinar la construcción
    del vector de intereses vocacionales del estudiante.
    """

    def execute(self, data: StudentInputData) -> RiasecVector:
        """
        Ejecuta el constructor de dominio para generar el vector RIASEC final.
        """
        return VocationalVectorBuilder.build_vector(data)
