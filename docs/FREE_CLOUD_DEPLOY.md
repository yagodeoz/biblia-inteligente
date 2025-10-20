# 🆓 Deploy Backend GRATIS en la Nube

Guía paso a paso para desplegar tu backend **sin pagar nada**.

## 🎯 Mejores Opciones Gratuitas

| Plataforma | Limitaciones | Ollama | Setup |
|------------|-------------|--------|-------|
| **Render.com** ⭐ | Sleep después 15 min | ❌ | 5 min |
| **Railway** | 500 hrs/mes (~$5) | ❌ | 5 min |
| **Fly.io** | 3 apps, 256MB | ❌ | 10 min |
| **PythonAnywhere** | Persistente | ❌ | 15 min |

**Recomendación:** Render.com (más fácil y confiable)

---

## 🚀 Opción 1: Render.com (Recomendado - 100% Gratis)

**Pros:**
- ✅ Completamente gratis
- ✅ No requiere tarjeta
- ✅ SSL automático
- ✅ Deploy automático desde GitHub

**Cons:**
- ⏰ Se "duerme" después de 15 min sin uso (tarda ~30 seg en despertar)

### Paso 1: Generar Datos Localmente

```bash
cd /Users/bsegovia/proyectos/proyectoBibliaIA

# Generar datos de la Biblia
cd scripts
python prepare_data.py

# Esto crea backend/app/data/bible_split/
```

### Paso 2: Subir a GitHub

```bash
# Volver a la raíz
cd /Users/bsegovia/proyectos/proyectoBibliaIA

# Inicializar git (si no lo has hecho)
git init
git add .
git commit -m "Backend con datos de la Biblia"

# Crear repo en GitHub
# Ve a: https://github.com/new
# Nombre: biblia-inteligente

# Conectar y subir
git remote add origin https://github.com/TU_USUARIO/biblia-inteligente.git
git branch -M main
git push -u origin main
```

### Paso 3: Deploy en Render

1. **Ir a Render**: https://render.com/
2. **Sign Up / Login** (con GitHub - NO requiere tarjeta)
3. **New** → **Web Service**
4. **Connect a repository** → Selecciona `biblia-inteligente`
5. Render detectará `render.yaml` automáticamente

### Paso 4: Configurar

Render leerá `render.yaml`, pero verifica:

- **Name:** `biblia-inteligente-api`
- **Environment:** `Python`
- **Region:** Cerca de ti (Oregon, Frankfurt, etc.)
- **Branch:** `main`
- **Build Command:** 
  ```bash
  pip install -r backend/requirements.txt
  ```
- **Start Command:**
  ```bash
  cd backend && uvicorn app.main:app --host 0.0.0.0 --port $PORT
  ```

### Paso 5: Variables de Entorno

En la sección **Environment**, añade:

```env
PYTHON_VERSION=3.11.0
USE_FREE_IA=false
OPENAI_API_KEY=sk-proj-tu-key-aqui
PORT=10000
```

**💡 Tip:** Si no quieres usar OpenAI (es de pago), deja las prédicas deshabilitadas por ahora.

### Paso 6: ¡Deploy!

- Clic en **Create Web Service**
- Espera ~5-8 minutos (primera vez)
- Render te dará una URL: `https://biblia-inteligente-api.onrender.com`

### Paso 7: Probar

```bash
# Verificar salud
curl https://tu-app.onrender.com/health

# Ver documentación
# Abre en navegador: https://tu-app.onrender.com/docs
```

---

## 🚀 Opción 2: Railway (500 horas gratis/mes)

**Pros:**
- ✅ 500 horas gratis (~$5 de crédito)
- ✅ No se duerme
- ✅ Muy rápido

**Cons:**
- 💳 Requiere tarjeta (pero NO se cobra si no pasas el límite)

### Setup Rápido

1. Ve a https://railway.app/
2. Sign up con GitHub
3. **New Project** → **Deploy from GitHub repo**
4. Selecciona `biblia-inteligente`
5. Railway detecta Python automáticamente

### Variables de Entorno

```env
OPENAI_API_KEY=tu-key
USE_FREE_IA=false
PYTHON_VERSION=3.11
```

### Generar Datos

Railway NO ejecutará el script ETL por defecto. **Sube los datos pre-generados:**

```bash
# Local
cd scripts
python prepare_data.py

# Commitear datos
git add backend/app/data/bible_split/
git commit -m "Add bible data"
git push

# Railway redeploya automáticamente
```

**URL:** `https://biblia-inteligente-production.up.railway.app`

---

## 🚀 Opción 3: Fly.io Free Tier

**Pros:**
- ✅ Gratis para 3 apps
- ✅ No se duerme
- ✅ 256MB RAM gratis

**Cons:**
- 💳 Requiere tarjeta
- 📦 Más técnico (usa Docker)

### Setup

```bash
# Instalar Fly CLI
curl -L https://fly.io/install.sh | sh

# Login
fly auth login

# Crear app
fly launch --name biblia-api --region mia --no-deploy

# Configurar
fly secrets set OPENAI_API_KEY=tu-key
fly secrets set USE_FREE_IA=false

# Deploy
fly deploy
```

**URL:** `https://biblia-api.fly.dev`

---

## 🆓 Opción 4: Sin IA (Solo Búsqueda Bíblica)

Si quieres **100% gratis SIN usar OpenAI** (que sí cuesta), despliega solo las funciones de búsqueda:

### Modificar backend para modo "solo lectura"

Edita `backend/.env`:

```env
# NO configurar OpenAI
USE_FREE_IA=false
DISABLE_AI_FEATURES=true
```

Luego despliega en Render (gratis) y tendrás:
- ✅ Búsqueda de versículos
- ✅ Consulta de libros
- ✅ API REST completa
- ❌ Sin generación de prédicas (requiere IA)

---

## 💡 Solución Híbrida (Recomendada)

**Backend Gratis + IA Local:**

1. **Render.com (gratis):** Para servir la Biblia y búsquedas
2. **Tu PC local:** Para generar prédicas con Ollama gratis

```bash
# Backend en nube (sin IA)
https://tu-app.onrender.com → Solo búsquedas

# Para prédicas, usa backend local:
http://localhost:8000 → Con Ollama gratis
```

En el frontend, puedes tener dos URLs:

```typescript
// frontend/src/hooks/useApi.ts
const API_BIBLE = 'https://tu-app.onrender.com';  // Gratis en nube
const API_AI = 'http://localhost:8000';            // Local con Ollama
```

---

## 📊 Comparación Detallada

| Plataforma | Costo | Sleep | RAM | Deploy | Ollama Posible |
|------------|-------|-------|-----|--------|----------------|
| **Render Free** | $0 | Sí (15min) | 512MB | Auto | ❌ |
| **Railway Free** | $0* | No | 512MB | Auto | ❌ |
| **Fly.io Free** | $0* | No | 256MB | Manual | ❌ |
| **Vercel** | $0 | No | N/A | Auto | ❌ (solo frontend) |

*Requiere tarjeta pero no cobra si no excedes límite

---

## 🎯 Mi Recomendación para Ti

### Setup Completo Gratis:

```
1. Render.com (backend sin IA) → GRATIS
   - Búsquedas
   - Consultas de versículos
   
2. Tu PC (con Ollama) → GRATIS
   - Generación de prédicas
   - Análisis con IA
   
3. Vercel (frontend) → GRATIS
   - Interfaz web
```

**Total:** $0/mes

### Paso a Paso:

```bash
# 1. Generar datos
cd scripts
python prepare_data.py

# 2. Subir a GitHub
git add .
git commit -m "Backend ready"
git push

# 3. Deploy backend en Render (sin IA)
# Ir a render.com y conectar repo

# 4. Para IA, usar Ollama local
ollama serve
# Deja corriendo en tu PC

# 5. Frontend apunta a:
# - Render para búsquedas (nube)
# - localhost:8000 para IA (local)
```

---

## 🔧 Configuración para Render Gratis

### render.yaml Optimizado

```yaml
services:
  - type: web
    name: biblia-api-free
    env: python
    plan: free
    buildCommand: |
      pip install -r backend/requirements.txt
    startCommand: |
      cd backend && uvicorn app.main:app --host 0.0.0.0 --port $PORT
    envVars:
      - key: PYTHON_VERSION
        value: 3.11.0
      - key: USE_FREE_IA
        value: false
      - key: DISABLE_AI_ENDPOINTS
        value: true
```

Esto deshabilitará los endpoints de IA para evitar errores.

---

## ⚡ Deploy en 3 Minutos (Render)

```bash
# Terminal
cd /Users/bsegovia/proyectos/proyectoBibliaIA
cd scripts && python prepare_data.py
cd ..
git add .
git commit -m "Ready for deploy"
git push

# Navegador
1. render.com
2. New > Web Service
3. Connect repo
4. Create
5. ¡Listo!
```

**URL:** `https://biblia-api-free.onrender.com`

---

## 🐛 Problemas Comunes

### "App se duerme"
**Solución:** Es normal en plan gratis. Primer request tarda ~30 seg.

**Workaround:**
```bash
# Crear script que haga ping cada 14 min
# (desde otro servicio gratis como cron-job.org)
curl https://tu-app.onrender.com/health
```

### "No hay datos"
**Solución:** Sube los archivos JSON pre-generados:
```bash
git add backend/app/data/bible_split/
git push
```

### "Out of memory"
**Solución:** Plan gratis tiene 512MB. Es suficiente para la Biblia pero no para Ollama.

---

## 💰 Si Quieres Ollama en la Nube

**Opción más barata con Ollama:**

**DigitalOcean Droplet** ($6/mes):
- 1GB RAM
- Puedes instalar Ollama
- Control total

Pero NO es gratis. Para gratis, usa Ollama local en tu PC.

---

## 🎉 Resultado Final Gratis

Con esta configuración tendrás:

✅ **Backend en nube** (Render) - $0
✅ **Frontend en nube** (Vercel) - $0
✅ **Base de datos Biblia** - Incluida
✅ **IA local** (Ollama en tu PC) - $0
✅ **SSL/HTTPS** - Incluido
✅ **Deploy automático** - Incluido

**Total: $0/mes** 🎉

---

## 📚 Próximos Pasos

1. Lee esta guía completa
2. Sube tu proyecto a GitHub
3. Deploy en Render (5 minutos)
4. Actualiza frontend con la URL
5. ¡Listo!

**¿Necesitas ayuda?** Te guío paso a paso por el que prefieras.

