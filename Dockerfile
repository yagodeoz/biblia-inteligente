# Dockerfile para deployment en la nube
FROM python:3.11-slim

WORKDIR /app

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    curl \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copiar requirements
COPY backend/requirements.txt backend/requirements.txt
COPY scripts/requirements.txt scripts/requirements.txt

# Instalar dependencias Python
RUN pip install --no-cache-dir -r backend/requirements.txt
RUN pip install --no-cache-dir -r scripts/requirements.txt

# Copiar código
COPY backend/ backend/
COPY scripts/ scripts/

# Generar datos de la Biblia (si existe el archivo USFX)
RUN cd scripts && python prepare_data.py || echo "⚠️ No se generaron datos. Coloca archivos JSON manualmente."

# Crear directorios necesarios
RUN mkdir -p backend/app/data

# Exponer puerto
ENV PORT=8000
EXPOSE 8000

# Comando de inicio
CMD cd backend && uvicorn app.main:app --host 0.0.0.0 --port $PORT

