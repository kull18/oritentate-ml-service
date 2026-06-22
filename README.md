# Oriéntate+ - Machine Learning & Recommendation Service

Este microservicio se encarga del cálculo y normalización de perfiles de intereses vocacionales (RIASEC), cálculo de afinidad/compatibilidad con carreras universitarias mediante similitud de coseno, y la clasificación/agrupamiento de estudiantes usando un modelo de K-Means.

El servicio está implementado en **Python (FastAPI)** y sigue los principios de la **Arquitectura Hexagonal (Arquitectura Limpia)**.

---

## 1. Estructura de Arquitectura Hexagonal

El proyecto está organizado en las siguientes capas lógicas:

- **`app/core/`**: Configuraciones del entorno (usando Pydantic Settings), constantes y ajustes globales.
- **`app/domain/`**: Capa interna pura. Contiene las entidades (`models.py`) y la lógica matemática/construcción del vector de Holland (`builder.py`). No tiene dependencias de frameworks ni librerías externas de persistencia o red.
- **`app/application/`**: Reglas de negocio de la aplicación.
  - **`ports/inputs.py`**: Puertos de Entrada. Interfaces de los Casos de Uso que la capa externa (controladores API) puede invocar.
  - **`ports/outputs.py`**: Puertos de Salida. Interfaces abstractas de servicios externos o adaptadores secundarios (ej. cargador/persistencia de modelos).
  - **`services/`**: Implementaciones de los casos de uso (`student_vector_service.py`, `compatibility_service.py`, `clustering_service.py`).
- **`app/infrastructure/`**: Capa externa de adaptadores concretos.
  - **`api/`**: Adaptador primario. Define los controladores HTTP (`endpoints.py`) y la validación de peticiones/respuestas (`schemas.py`) con FastAPI.
  - **`adapters/`**: Adaptadores secundarios. Implementaciones concretas de persistencia de modelos de ML (`joblib_model_persister.py`).
- **`app/dependencies.py`**: Inyector de dependencias encargado de cablear de forma manual todas las capas (instancia adaptadores concretos e inyecta servicios a los endpoints).
- **`app/main.py`**: Punto de entrada de la aplicación FastAPI.

---

## 2. Requisitos y Ejecución Local

### Prerrequisitos
- Python 3.10 o superior instalado localmente, O
- Docker y Docker Compose.

### Opción A: Ejecución con Docker Compose (Recomendado)
Para levantar el servicio de manera rápida con todas sus dependencias científicas empaquetadas:

```bash
# Levantar el servicio
docker-compose up --build
```
El servicio estará disponible en: [http://localhost:8000](http://localhost:8000)

### Opción B: Ejecución Local en Entorno Virtual
Si deseas ejecutarlo y depurarlo de forma nativa en tu máquina:

1. **Crear e iniciar un entorno virtual:**
   ```bash
   python -m venv venv
   # En Windows (PowerShell)
   .\venv\Scripts\Activate.ps1
   # En Linux/macOS
   source venv/bin/activate
   ```

2. **Instalar las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Ejecutar el servidor localmente con recarga automática:**
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```
   El servidor estará disponible en: [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## 3. Verificación de Endpoints de la API

La API cuenta con documentación Swagger autogenerada accesible desde el navegador en:
👉 [http://localhost:8000/api/v1/docs](http://localhost:8000/api/v1/docs)

A continuación se detallan ejemplos de peticiones utilizando `curl` para realizar pruebas manuales:

### A. Construir Vector del Estudiante
**Endpoint**: `POST /api/v1/ai/ml/build-student-vector`

Recibe el perfil declarado y las puntuaciones cuantitativas de minijuegos del estudiante, procesa los datos y retorna el vector RIASEC normalizado.

```bash
curl -X 'POST' \
  'http://localhost:8000/api/v1/ai/ml/build-student-vector' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "profile": {
    "interests": ["tecnología", "programación", "diseño creativo"],
    "preferred_areas": ["ciencias de la computación"]
  },
  "minigames": [
    {
      "game_id": "game_01",
      "riasec_scores": {
        "R": 2.0, "I": 5.0, "A": 3.0, "S": 1.0, "E": 1.0, "C": 2.0
      }
    }
  ]
}'
```

---

### B. Compatibilidad de Carrera
**Endpoint**: `POST /api/v1/ai/ml/career-compatibility`

Calcula la afinidad vocacional entre el vector del alumno y el vector de una carrera universitaria mediante la similitud de coseno.

```bash
curl -X 'POST' \
  'http://localhost:8000/api/v1/ai/ml/career-compatibility' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "student_vector": {
    "R": 0.1, "I": 0.5, "A": 0.2, "S": 0.05, "E": 0.05, "C": 0.1
  },
  "career_vector": {
    "R": 0.15, "I": 0.55, "A": 0.1, "S": 0.0, "E": 0.0, "C": 0.2
  }
}'
```

---

### C. Clasificación en Clúster Vocacional
**Endpoint**: `POST /api/v1/ai/ml/cluster-student`

Asigna al alumno a un clúster de comportamiento vocacional usando un modelo K-Means.

```bash
curl -X 'POST' \
  'http://localhost:8000/api/v1/ai/ml/cluster-student' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "student_vector": {
    "R": 0.15, "I": 0.45, "A": 0.25, "S": 0.05, "E": 0.05, "C": 0.05
  }
}'
```
*(Nota: Si no existe un modelo K-Means pre-entrenado en la ruta configurada, el servicio autogenerará y entrenará un modelo K-Means con datos sintéticos representativos de forma automática, guardándolo en la ruta configurada).*
