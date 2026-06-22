import os
import joblib
from typing import Any
from app.application.ports.outputs import ModelPersisterPort

class JoblibModelPersister(ModelPersisterPort):
    """
    Adaptador secundario concreto para cargar y guardar modelos utilizando Joblib.
    """

    def load_model(self, model_path: str) -> Any:
        """
        Carga un modelo entrenado desde el sistema de archivos.
        """
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Archivo de modelo no encontrado en la ruta: {model_path}")
        return joblib.load(model_path)

    def save_model(self, model: Any, model_path: str) -> None:
        """
        Guarda un modelo entrenado en el sistema de archivos en formato joblib.
        """
        # Crear directorios padres si no existen
        dir_name = os.path.dirname(model_path)
        if dir_name:
            os.makedirs(dir_name, exist_ok=True)
        
        joblib.dump(model, model_path)
