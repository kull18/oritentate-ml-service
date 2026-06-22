import numpy as np
from typing import Any
from app.application.ports.inputs import ClusterStudentUseCase
from app.application.ports.outputs import ModelPersisterPort
from app.domain.models import RiasecVector
from app.core.config import settings

class ClusteringService(ClusterStudentUseCase):
    """
    Servicio de aplicación encargado de agrupar o segmentar alumnos
    en clústeres vocacionales utilizando un modelo K-Means persistido.
    """

    def __init__(self, model_persister: ModelPersisterPort):
        self.model_persister = model_persister
        self._model: Any = None

    def _get_model(self) -> Any:
        """
        Carga de forma perezosa el modelo de K-Means o genera un mock inicial
        si no se encuentra el archivo .joblib configurado.
        """
        if self._model is None:
            try:
                # Intentamos cargar el modelo real con el puerto de salida
                self._model = self.model_persister.load_model(settings.MODEL_PATH)
            except Exception as e:
                # Si no existe o falla, entrenamos y usamos un K-Means mock inicial
                # con datos sintéticos alineados con los 6 rasgos RIASEC
                from sklearn.cluster import KMeans
                
                # Datos de entrenamiento mock (6 características correspondientes a RIASEC)
                # Representamos perfiles puros para tener clusters diferenciados
                mock_data = np.array([
                    [1.0, 0.1, 0.1, 0.0, 0.0, 0.0],  # Perfil Realista dominante
                    [0.9, 0.2, 0.1, 0.0, 0.1, 0.1],
                    [0.1, 1.0, 0.2, 0.1, 0.0, 0.0],  # Perfil Investigador dominante
                    [0.0, 0.9, 0.3, 0.2, 0.1, 0.0],
                    [0.1, 0.1, 0.9, 0.3, 0.2, 0.0],  # Perfil Artístico dominante
                    [0.0, 0.2, 1.0, 0.2, 0.1, 0.1],
                    [0.0, 0.0, 0.2, 0.9, 0.3, 0.2],  # Perfil Social dominante
                    [0.1, 0.1, 0.1, 1.0, 0.2, 0.1],
                    [0.1, 0.0, 0.1, 0.3, 0.9, 0.2],  # Perfil Emprendedor dominante
                    [0.2, 0.1, 0.0, 0.2, 1.0, 0.3],
                    [0.1, 0.2, 0.0, 0.1, 0.2, 0.9],  # Perfil Convencional dominante
                    [0.0, 0.1, 0.1, 0.2, 0.1, 1.0]
                ])

                # Asignamos 3 clústeres representativos por simplicidad
                kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
                kmeans.fit(mock_data)
                self._model = kmeans

                # Intentamos guardar el modelo mock recién creado para futuros usos
                try:
                    self.model_persister.save_model(self._model, settings.MODEL_PATH)
                except Exception:
                    pass  # Si no se puede guardar por permisos o ruta, continuamos en memoria

        return self._model

    def execute(self, student_vector: RiasecVector) -> int:
        """
        Clasifica el vector del estudiante y retorna el ID del clúster vocacional (0, 1 o 2).
        """
        model = self._get_model()
        arr_student = np.array(student_vector.to_array()).reshape(1, -1)
        
        # Predicción del clúster
        cluster_id = int(model.predict(arr_student)[0])
        return cluster_id
