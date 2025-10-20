# 🚀 Deploy del Backend - Inicio Rápido

Guía de 5 minutos para desplegar tu backend en la nube.

## ⚡ Opción más Rápida: Railway.app

### 1️⃣ Preparar Proyecto (2 minutos)

```bash
cd /Users/bsegovia/proyectos/proyectoBibliaIA

# Inicializar git si no lo has hecho
git init
git add .
git commit -m "Initial commit"

# Crear repo en GitHub
# Ve a github.com/new y crea un repo llamado "biblia-inteligente"

# Conectar y subir
git remote add origin https://github.com/TU_USUARIO/biblia-inteligente.git
git branch -M main
git push -u origin main
```

### 2️⃣ Deploy en Railway (3 minutos)

1. **Ir a Railway**: https://railway.app/
2. **Login con GitHub**
3. **New Project** → **Deploy from GitHub repo**
4. **Seleccionar** tu repo `biblia-inteligente`
5. **Railway detectará** Python automáticamente

### 3️⃣ Configurar Variables

En Railway, pestaña **Variables**, añade:

```
OPENAI_API_KEY=sk-proj-tu-api-key
USE_FREE_IA=false
PYTHON_VERSION=3.11
```

### 4️⃣ Generar Datos

**Importante:** Railway NO ejecutará el ETL automáticamente. Opciones:

**Opción A: Subir datos pre-generados (Recomendado)**

```bash
# Local, genera los datos
cd scripts
python prepare_data.py

# Commitea los archivos split (son más pequeños)
git add backend/app/data/bible_split/
git commit -m "Add bible data"
git push

# Railway hará redeploy automático
```

**Opción B: Generar en Railway**

Añade en Railway > Settings > Build Command:
```bash
cd scripts && pip install lxml && python prepare_data.py
```

### 5️⃣ ¡Listo!

Railway te dará una URL:
```
https://biblia-inteligente-production.up.railway.app
```

Prueba:
```bash
curl https://tu-url.railway.app/health
```

## 📱 Conectar Frontend

Actualiza `frontend/src/hooks/useApi.ts`:

```typescript
const API_BASE_URL = 'https://tu-url.railway.app';
```

---

## 🆓 Alternativa Gratuita: Render.com

### Setup

```bash
# Ya está listo, tienes render.yaml en el proyecto
git add render.yaml
git commit -m "Add render config"
git push
```

### Deploy

1. Ve a https://render.com/
2. **New** → **Web Service**
3. Conecta GitHub repo
4. Render detecta `render.yaml` automáticamente
5. Añade variables:
   - `OPENAI_API_KEY`
   - `USE_FREE_IA=false`
6. **Create Web Service**

**Nota:** Plan gratis se duerme después de 15 min sin uso.

---

## 🐳 Con Docker: Fly.io

```bash
# Instalar Fly CLI
brew install flyctl  # macOS
# O: curl -L https://fly.io/install.sh | sh

# Login
fly auth login

# Launch
fly launch --name biblia-api

# Configurar secretos
fly secrets set OPENAI_API_KEY=tu-key

# Deploy
fly deploy
```

---

## 💰 Costos Estimados

| Plataforma | Costo/mes | Plan |
|------------|-----------|------|
| Railway | $5 | Hobby |
| Render Free | $0 | Con sleep |
| Render Paid | $7 | Sin sleep |
| Fly.io | $5 | 1GB RAM |

---

## ⚠️ Importante Sobre Ollama

**Ollama NO funcionará** en Railway/Render/Fly.io plan básico porque:
- Requiere 2GB+ RAM
- Modelos pesan 2-7GB
- CPU intensivo

**Soluciones:**
1. **Usa OpenAI API** (recomendado para cloud)
2. **Upgrade a plan mayor** ($15-30/mes)
3. **DigitalOcean Droplet** ($12/mes con 2GB RAM)

---

## 🔄 Actualizar Deploy

```bash
# Hacer cambios
git add .
git commit -m "Update: descripción"
git push

# Railway/Render hacen redeploy automático
```

---

## 🐛 Problemas Comunes

### "Module not found"
```bash
# Verifica que requirements.txt esté en la raíz o ajusta el build command
```

### "Data not found"
```bash
# Sube los archivos JSON pre-generados
git add backend/app/data/bible_split/
git push
```

### "Port already in use"
```bash
# Railway maneja esto automáticamente con $PORT
```

---

## 📚 Guías Completas

- **Detalladas**: `docs/BACKEND_CLOUD_DEPLOY.md`
- **Con Ollama**: `docs/BACKEND_CLOUD_DEPLOY.md#opción-4-digitalocean`
- **Docker**: Ver `Dockerfile` en la raíz

---

**¿Necesitas ayuda?** Sigue la guía paso a paso en `docs/BACKEND_CLOUD_DEPLOY.md`

