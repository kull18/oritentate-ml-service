from app.domain.models import StudentInputData, RiasecVector

class VocationalVectorBuilder:
    """
    Implementación del constructor de vectores vocacionales (ADR-04).
    Combina información cualitativa del perfil (intereses del estudiante) y cuantitativa
    (puntuaciones de minijuegos) para construir un perfil vocacional RIASEC normalizado.
    """

    @staticmethod
    def build_vector(data: StudentInputData) -> RiasecVector:
        """
        Genera un vector RIASEC normalizado (las puntuaciones sumadas dan 1.0 o 100%)
        a partir del perfil de intereses y los minijuegos del estudiante.
        """
        # 1. Acumular puntuaciones de minijuegos
        r_sum = 0.0
        i_sum = 0.0
        a_sum = 0.0
        s_sum = 0.0
        e_sum = 0.0
        c_sum = 0.0

        for game in data.minigames:
            r_sum += max(0.0, game.riasec_scores.R)
            i_sum += max(0.0, game.riasec_scores.I)
            a_sum += max(0.0, game.riasec_scores.A)
            s_sum += max(0.0, game.riasec_scores.S)
            e_sum += max(0.0, game.riasec_scores.E)
            c_sum += max(0.0, game.riasec_scores.C)

        # 2. Mapeo cualitativo de palabras clave de intereses
        # Cada coincidencia sumará un peso leve (por ejemplo, 1.5 puntos) al rasgo correspondiente
        interest_weight = 1.5
        interest_mapping = {
            # Realista (R)
            "mecanica": "R", "construccion": "R", "herramientas": "R", "deportes": "R", "agricultura": "R",
            # Investigador (I)
            "tecnologia": "I", "ciencia": "I", "investigacion": "I", "matematicas": "I", "programacion": "I",
            # Artístico (A)
            "arte": "A", "musica": "A", "diseno": "A", "escritura": "A", "teatro": "A", "creatividad": "A",
            # Social (S)
            "social": "S", "ayuda": "S", "ensenanza": "S", "psicologia": "S", "salud": "S", "comunidad": "S",
            # Emprendedor (E)
            "negocios": "E", "liderazgo": "E", "finanzas": "E", "ventas": "E", "proyectos": "E", "marketing": "E",
            # Convencional (C)
            "administracion": "C", "organizacion": "C", "archivos": "C", "contabilidad": "C", "datos": "C"
        }

        # Procesar intereses declarados
        for interest in data.profile.interests:
            interest_lower = interest.lower().strip()
            for keyword, dimension in interest_mapping.items():
                if keyword in interest_lower:
                    if dimension == "R": r_sum += interest_weight
                    elif dimension == "I": i_sum += interest_weight
                    elif dimension == "A": a_sum += interest_weight
                    elif dimension == "S": s_sum += interest_weight
                    elif dimension == "E": e_sum += interest_weight
                    elif dimension == "C": c_sum += interest_weight

        # Procesar áreas preferidas declaradas
        for area in data.profile.preferred_areas:
            area_lower = area.lower().strip()
            for keyword, dimension in interest_mapping.items():
                if keyword in area_lower:
                    if dimension == "R": r_sum += interest_weight
                    elif dimension == "I": i_sum += interest_weight
                    elif dimension == "A": a_sum += interest_weight
                    elif dimension == "S": s_sum += interest_weight
                    elif dimension == "E": e_sum += interest_weight
                    elif dimension == "C": c_sum += interest_weight

        # 3. Sumar total y normalizar
        total = r_sum + i_sum + a_sum + s_sum + e_sum + c_sum
        
        if total <= 0.0:
            # En caso de que no haya datos cargados, asignamos una distribución uniforme por defecto
            uniform_val = round(1.0 / 6.0, 4)
            return RiasecVector(
                R=uniform_val,
                I=uniform_val,
                A=uniform_val,
                S=uniform_val,
                E=uniform_val,
                C=uniform_val
            )

        # Retornar el vector normalizado
        return RiasecVector(
            R=round(r_sum / total, 4),
            I=round(i_sum / total, 4),
            A=round(a_sum / total, 4),
            S=round(s_sum / total, 4),
            E=round(e_sum / total, 4),
            C=round(c_sum / total, 4)
        )
