from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    """
    Configuración global del microservicio utilizando Pydantic Settings.
    Mapea automáticamente las variables de entorno o un archivo `.env`.
    """
    PROJECT_NAME: str = "Oriéntate+ Machine Learning & Recommendation Service"
    API_V1_STR: str = "/api/v1"
    ENV: str = "development"
    
    # Ruta del archivo serializado para persistencia del modelo K-Means
    MODEL_PATH: str = "models/kmeans_model.joblib"

    # Configuración de Pydantic Settings
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore"
    )

settings = Settings()
