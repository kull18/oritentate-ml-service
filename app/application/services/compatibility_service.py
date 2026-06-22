import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from app.application.ports.inputs import CalculateCompatibilityUseCase
from app.domain.models import RiasecVector

class CompatibilityService(CalculateCompatibilityUseCase):
    """
    Servicio de aplicación encargado de calcular el grado de compatibilidad
    entre el vector vocacional de un alumno y el perfil de una carrera
    utilizando la métrica de similitud de coseno.
    """

    def execute(self, student_vector: RiasecVector, career_vector: RiasecVector) -> float:
        """
        Calcula la similitud de coseno entre los dos vectores RIASEC de 6 dimensiones.
        Retorna un porcentaje formateado de afinidad (0.0 a 100.0).
        """
        # Convertir a arrays de NumPy y redimensionar a 2D (1 fila, 6 columnas)
        arr_student = np.array(student_vector.to_array()).reshape(1, -1)
        arr_career = np.array(career_vector.to_array()).reshape(1, -1)

        # Calcular la similitud de coseno
        # La similitud resultante estará entre -1.0 y 1.0. Para vectores no negativos (como los RIASEC),
        # estará entre 0.0 y 1.0.
        sim = cosine_similarity(arr_student, arr_career)[0][0]

        # Asegurar límites lógicos y transformar en porcentaje
        percentage = float(max(0.0, min(100.0, sim * 100.0)))

        return round(percentage, 2)
