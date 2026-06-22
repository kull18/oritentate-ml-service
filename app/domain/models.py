from pydantic import BaseModel, Field

class RiasecVector(BaseModel):
    """
    Modelo de dominio que representa los 6 rasgos del perfil vocacional RIASEC de Holland:
    - R: Realista (Realistic)
    - I: Investigador (Investigative)
    - A: Artístico (Artistic)
    - S: Social (Social)
    - E: Emprendedor (Enterprising)
    - C: Convencional (Conventional)
    """
    R: float = Field(default=0.0, description="Puntuación de orientación Realista")
    I: float = Field(default=0.0, description="Puntuación de orientación Investigadora")
    A: float = Field(default=0.0, description="Puntuación de orientación Artística")
    S: float = Field(default=0.0, description="Puntuación de orientación Social")
    E: float = Field(default=0.0, description="Puntuación de orientación Emprendedora")
    C: float = Field(default=0.0, description="Puntuación de orientación Convencional")

    def to_array(self) -> list[float]:
        """Convierte las puntuaciones RIASEC en una lista ordenada de punto flotante."""
        return [self.R, self.I, self.A, self.S, self.E, self.C]

    @classmethod
    def from_array(cls, values: list[float]) -> "RiasecVector":
        """Crea un vector RIASEC a partir de una lista ordenada de 6 números."""
        if len(values) != 6:
            raise ValueError("El vector de Holland (RIASEC) debe contener exactamente 6 elementos.")
        return cls(
            R=float(values[0]),
            I=float(values[1]),
            A=float(values[2]),
            S=float(values[3]),
            E=float(values[4]),
            C=float(values[5])
        )


class StudentProfile(BaseModel):
    """
    Representa el perfil declarado por el estudiante, que incluye sus intereses declarados.
    """
    interests: list[str] = Field(default_factory=list, description="Lista de intereses explícitos declarados por el estudiante")
    preferred_areas: list[str] = Field(default_factory=list, description="Áreas académicas de preferencia")


class MinigameScore(BaseModel):
    """
    Puntuación final del estudiante obtenida en un minijuego evaluativo.
    Aporta pesos directos a los rasgos RIASEC de Holland.
    """
    game_id: str = Field(..., description="Identificador único del minijuego")
    riasec_scores: RiasecVector = Field(..., description="Vector de puntuaciones RIASEC evaluadas en el minijuego")


class StudentInputData(BaseModel):
    """
    Agregado de entrada para la construcción del vector vocacional.
    Combina el perfil general del estudiante con las puntuaciones de los minijuegos realizados.
    """
    profile: StudentProfile = Field(..., description="Perfil declarativo del alumno")
    minigames: list[MinigameScore] = Field(default_factory=list, description="Puntuaciones de minijuegos completados")
