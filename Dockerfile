# --- Stage 1: Build dependencies ---
FROM python:3.11-slim AS builder

WORKDIR /build

# Instalar dependencias del sistema necesarias para compilar algunas librerías
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

# Instalar las dependencias de Python de forma local para el usuario
RUN pip install --no-cache-dir --user -r requirements.txt

# --- Stage 2: Final runner image ---
FROM python:3.11-slim AS runner

WORKDIR /workspace

# Copiar las librerías instaladas en el stage anterior
COPY --from=builder /root/.local /root/.local
COPY . /workspace

# Asegurar que el PATH incluya el directorio de ejecutables de usuario
ENV PATH=/root/.local/bin:$PATH
ENV PYTHONUNBUFFERED=1

EXPOSE 8000

# Comando para arrancar el servidor uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
