from abc import ABC, abstractmethod
from typing import Any

class ModelPersisterPort(ABC):
    """
    Puerto de salida para el cargado y guardado de modelos entrenados de Machine Learning (ej. .joblib).
    """

    @abstractmethod
    def load_model(self, model_path: str) -> Any:
        """
        Carga y deserializa un modelo desde la ruta dada.
        """
        pass

    @abstractmethod
    def save_model(self, model: Any, model_path: str) -> None:
        """
        Serializa y guarda un modelo entrenado en la ruta dada.
        """
        pass
