# ☁️ Desplegar Backend en la Nube - Guía Práctica

Esta guía te muestra cómo desplegar el backend de Biblia Inteligente en la nube paso a paso.

## 🎯 Opciones Recomendadas (Ordenadas por Facilidad)

| Plataforma | Dificultad | Costo | Ollama | Build Time |
|------------|------------|-------|--------|------------|
| **Railway** | ⭐ Muy Fácil | $5-10/mes | ❌ No | ~5 min |
| **Render** | ⭐⭐ Fácil | $7/mes | ❌ No | ~8 min |
| **Fly.io** | ⭐⭐⭐ Media | $5-15/mes | ✅ Sí | ~10 min |
| **DigitalOcean** | ⭐⭐⭐⭐ Avanzado | $6/mes | ✅ Sí | ~20 min |

**Recomendación:** Railway para empezar, DigitalOcean si necesitas Ollama.

## 🚀 Opción 1: Railway (Más Fácil - Recomendado)

**Pros:** Deploy automático, gratis para empezar, muy fácil  
**Cons:** No soporta Ollama (usa OpenAI API)

### Paso 1: Preparar el Proyecto

```bash
cd /Users/bsegovia/proyectos/proyectoBibliaIA

# Crear archivo para Railway
cat > railway.json << 'EOF'
{
  "$schema": "https://railway.app/railway.schema.json",
  "build": {
    "builder": "NIXPACKS",
    "buildCommand": "cd backend && pip install -r requirements.txt && cd ../scripts && python prepare_data.py"
  },
  "deploy": {
    "startCommand": "cd backend && uvicorn app.main:app --host 0.0.0.0 --port $PORT",
    "restartPolicyType": "ON_FAILURE",
    "restartPolicyMaxRetries": 10
  }
}
EOF

# Crear Procfile para Railway
cat > Procfile << 'EOF'
web: cd backend && uvicorn app.main:app --host 0.0.0.0 --port $PORT
EOF
```

### Paso 2: Subir a GitHub

```bash
# Si no tienes git inicializado
git init
git add .
git commit -m "Initial commit - Biblia Inteligente"

# Crear repo en GitHub (ve a github.com/new)
git remote add origin https://github.com/TU_USUARIO/biblia-inteligente.git
git branch -M main
git push -u origin main
```

### Paso 3: Deploy en Railway

1. Ve a https://railway.app/
2. Clic en "Start a New Project"
3. Selecciona "Deploy from GitHub repo"
4. Conecta tu cuenta de GitHub
5. Selecciona el repo `biblia-inteligente`

### Paso 4: Configurar Variables de Entorno

En Railway, ve a Variables y añade:

```env
OPENAI_API_KEY=tu-api-key-de-openai
USE_FREE_IA=false
PORT=8000
PYTHON_VERSION=3.11
```

### Paso 5: Obtener la URL

Railway te dará una URL como:
```
https://biblia-inteligente-production.up.railway.app
```

¡Listo! Tu API está en: `https://tu-url.railway.app/docs`

---

## 🚀 Opción 2: Render.com (Fácil)

**Pros:** Plan gratuito, fácil configuración  
**Cons:** Se duerme después de 15 min sin uso (plan gratis)

### Paso 1: Crear render.yaml

```bash
cat > render.yaml << 'EOF'
services:
  - type: web
    name: biblia-inteligente-api
    env: python
    plan: free  # O 'starter' para $7/mes sin sleep
    buildCommand: |
      pip install -r backend/requirements.txt
      cd scripts && python prepare_data.py
    startCommand: cd backend && uvicorn app.main:app --host 0.0.0.0 --port $PORT
    envVars:
      - key: PYTHON_VERSION
        value: 3.11.0
      - key: OPENAI_API_KEY
        sync: false
      - key: USE_FREE_IA
        value: false
EOF
```

### Paso 2: Deploy

1. Sube a GitHub (si no lo has hecho)
2. Ve a https://render.com/
3. Clic en "New" > "Web Service"
4. Conecta tu repo de GitHub
5. Render detectará `render.yaml` automáticamente
6. Añade las variables de entorno
7. Clic en "Create Web Service"

**URL:** `https://biblia-inteligente-api.onrender.com`

---

## 🚀 Opción 3: Fly.io (Soporta Ollama!)

**Pros:** Soporta Ollama, muy rápido, $5/mes  
**Cons:** Requiere comandos de terminal

### Paso 1: Instalar Fly CLI

```bash
# macOS
brew install flyctl

# Linux
curl -L https://fly.io/install.sh | sh

# Windows
powershell -Command "iwr https://fly.io/install.ps1 -useb | iex"
```

### Paso 2: Login y Setup

```bash
# Login
fly auth login

# Crear app
fly launch --name biblia-inteligente-api --region mia
```

### Paso 3: Crear fly.toml

```toml
# fly.toml
app = "biblia-inteligente-api"
primary_region = "mia"

[build]
  builder = "paketobuildpacks/builder:base"
  buildpacks = ["gcr.io/paketo-buildpacks/python"]

[env]
  PORT = "8080"
  PYTHON_VERSION = "3.11"

[http_service]
  internal_port = 8080
  force_https = true
  auto_stop_machines = true
  auto_start_machines = true
  min_machines_running = 0
  processes = ["app"]

[[vm]]
  cpu_kind = "shared"
  cpus = 1
  memory_mb = 1024

[[services]]
  protocol = "tcp"
  internal_port = 8080
  processes = ["app"]

  [[services.ports]]
    port = 80
    handlers = ["http"]

  [[services.ports]]
    port = 443
    handlers = ["tls", "http"]
```

### Paso 4: Crear Dockerfile para Fly

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copiar requirements
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código
COPY backend/ ./backend/
COPY scripts/ ./scripts/

# Generar datos de la Biblia
RUN cd scripts && python prepare_data.py || echo "Error generando datos"

# Exponer puerto
EXPOSE 8080

# Comando de inicio
CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8080"]
```

### Paso 5: Deploy

```bash
# Configurar secretos
fly secrets set OPENAI_API_KEY=tu-api-key

# Deploy
fly deploy

# Ver logs
fly logs
```

**URL:** `https://biblia-inteligente-api.fly.dev`

### Opcional: Añadir Ollama en Fly.io

```bash
# Aumentar memoria (necesario para Ollama)
fly scale memory 2048

# Instalar Ollama en el contenedor
# Modificar Dockerfile:
```

```dockerfile
# Instalar Ollama
RUN curl -fsSL https://ollama.ai/install.sh | sh

# Descargar modelo
RUN ollama pull phi3  # Modelo pequeño

# Script de inicio que corre Ollama + FastAPI
CMD ollama serve & sleep 5 && uvicorn backend.app.main:app --host 0.0.0.0 --port 8080
```

---

## 🚀 Opción 4: DigitalOcean Droplet (Máximo Control)

**Pros:** Control total, Ollama funciona, $6/mes  
**Cons:** Requiere configuración manual

### Paso 1: Crear Droplet

1. Ve a https://digitalocean.com
2. Create > Droplets
3. Selecciona:
   - **Imagen:** Ubuntu 22.04
   - **Plan:** Basic - $6/mes (1GB RAM) o $12/mes (2GB para Ollama)
   - **Datacenter:** Más cercano a tus usuarios
4. Añade tu SSH key
5. Crea el Droplet

### Paso 2: Conectar por SSH

```bash
ssh root@tu-ip-del-droplet
```

### Paso 3: Setup Inicial

```bash
# Actualizar sistema
apt update && apt upgrade -y

# Instalar Python 3.11
apt install -y python3.11 python3.11-venv python3-pip git nginx

# Instalar Ollama (opcional)
curl -fsSL https://ollama.ai/install.sh | sh
ollama pull phi3  # Modelo pequeño
```

### Paso 4: Clonar Proyecto

```bash
# Crear usuario
adduser biblia
usermod -aG sudo biblia
su - biblia

# Clonar repo
git clone https://github.com/TU_USUARIO/biblia-inteligente.git
cd biblia-inteligente
```

### Paso 5: Setup Backend

```bash
# Crear venv
cd backend
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Generar datos
cd ../scripts
python prepare_data.py

# Configurar .env
cd ../backend
cat > .env << 'EOF'
USE_FREE_IA=true
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=phi3
PORT=8000
EOF
```

### Paso 6: Crear Servicio Systemd

```bash
sudo nano /etc/systemd/system/biblia-api.service
```

```ini
[Unit]
Description=Biblia Inteligente API
After=network.target

[Service]
Type=simple
User=biblia
WorkingDirectory=/home/biblia/biblia-inteligente/backend
Environment="PATH=/home/biblia/biblia-inteligente/backend/venv/bin"
ExecStart=/home/biblia/biblia-inteligente/backend/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

```bash
# Activar servicio
sudo systemctl daemon-reload
sudo systemctl enable biblia-api
sudo systemctl start biblia-api
sudo systemctl status biblia-api
```

### Paso 7: Configurar Nginx

```bash
sudo nano /etc/nginx/sites-available/biblia-api
```

```nginx
server {
    listen 80;
    server_name tu-dominio.com;  # O tu-ip

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

```bash
# Activar sitio
sudo ln -s /etc/nginx/sites-available/biblia-api /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### Paso 8: SSL con Let's Encrypt (Opcional)

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d tu-dominio.com
```

**URL:** `http://tu-ip` o `https://tu-dominio.com`

---

## 🔐 Configuración de Variables de Entorno

### Para Railway/Render (sin Ollama)

```env
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxx
USE_FREE_IA=false
PORT=8000
PYTHON_VERSION=3.11
```

### Para Fly.io/DigitalOcean (con Ollama)

```env
USE_FREE_IA=true
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=phi3
FREE_IA_BACKEND=ollama
PORT=8000
```

## 📊 Comparación de Costos

| Plataforma | Plan | CPU | RAM | Disco | Precio/mes | Ollama |
|------------|------|-----|-----|-------|------------|--------|
| Railway | Starter | Compartido | 512MB | 1GB | $5 | ❌ |
| Render | Free | Compartido | 512MB | 1GB | $0* | ❌ |
| Render | Starter | Compartido | 512MB | 1GB | $7 | ❌ |
| Fly.io | Free | Compartido | 256MB | 3GB | $0* | ❌ |
| Fly.io | Paid | 1 vCPU | 1GB | 3GB | $5 | ✅ |
| DigitalOcean | Basic | 1 vCPU | 1GB | 25GB | $6 | ✅ |
| DigitalOcean | + RAM | 1 vCPU | 2GB | 50GB | $12 | ✅ |

*Con limitaciones (sleep después de inactividad)

## 🎯 Recomendación por Caso de Uso

### Desarrollo/Pruebas
→ **Render Free** o **Fly.io Free**

### Producción sin Ollama
→ **Railway** ($5/mes) - Más fácil

### Producción con Ollama
→ **DigitalOcean** ($12/mes para 2GB RAM)

### Máximo Control
→ **DigitalOcean Droplet** + Docker

## 🔄 Actualizar el Deploy

### Railway/Render
```bash
git add .
git commit -m "Update"
git push
# Deploy automático
```

### Fly.io
```bash
fly deploy
```

### DigitalOcean
```bash
ssh biblia@tu-ip
cd biblia-inteligente
git pull
sudo systemctl restart biblia-api
```

## 📱 Conectar Frontend

Después de desplegar el backend, actualiza el frontend:

```typescript
// frontend/src/hooks/useApi.ts
const API_BASE_URL = 'https://tu-api.railway.app';
// o la URL que te dio tu proveedor
```

## 🐛 Troubleshooting

### Error 502 Bad Gateway
```bash
# Verificar que el servicio esté corriendo
sudo systemctl status biblia-api
sudo journalctl -u biblia-api -n 50
```

### Out of Memory
```bash
# Aumentar memoria swap (DigitalOcean)
sudo fallocate -l 2G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
```

### Ollama no responde
```bash
# Reiniciar Ollama
sudo systemctl restart ollama
```

## 📚 Recursos

- **Railway Docs**: https://docs.railway.app/
- **Render Docs**: https://render.com/docs
- **Fly.io Docs**: https://fly.io/docs/
- **DigitalOcean Tutorials**: https://www.digitalocean.com/community/tutorials

---

**¿Necesitas ayuda?** Elige una opción y seguimos paso a paso.

