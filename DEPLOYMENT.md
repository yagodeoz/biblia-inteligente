# 🚀 Guía de Despliegue - Biblia Inteligente

Esta guía cubre el despliegue en producción de la aplicación.

## 📋 Opciones de Despliegue

### Backend (FastAPI)

#### Opción 1: Railway.app (Recomendado - Gratis)

1. **Crea una cuenta** en [Railway.app](https://railway.app)

2. **Conecta tu repositorio** GitHub

3. **Crea un nuevo proyecto** desde el dashboard

4. **Configura variables de entorno:**
   ```
   OPENAI_API_KEY=tu-key
   PORT=8000
   ```

5. **Railway detectará** automáticamente Python y ejecutará:
   ```bash
   pip install -r backend/requirements.txt
   uvicorn app.main:app --host 0.0.0.0 --port $PORT
   ```

6. **Genera los datos** de la Biblia localmente y súbelos:
   ```bash
   # Ejecuta localmente
   python scripts/prepare_data.py
   
   # Commitea los archivos JSON
   git add backend/app/data/bible_split/
   git commit -m "chore: add bible data"
   git push
   ```

#### Opción 2: Render.com (Gratis)

1. Crea cuenta en [Render.com](https://render.com)

2. **New > Web Service**

3. Conecta tu repo

4. Configuración:
   - **Build Command:** `cd backend && pip install -r requirements.txt`
   - **Start Command:** `cd backend && uvicorn app.main:app --host 0.0.0.0 --port $PORT`

5. Variables de entorno: Igual que Railway

#### Opción 3: VPS (DigitalOcean, Linode, etc.)

```bash
# SSH al servidor
ssh user@tu-servidor

# Instala Python 3.11+
sudo apt update
sudo apt install python3.11 python3.11-venv

# Clona el repo
git clone tu-repo
cd biblia-inteligente

# Setup backend
cd backend
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Genera datos
cd ../scripts
python prepare_data.py

# Crea servicio systemd
sudo nano /etc/systemd/system/biblia-api.service
```

**Contenido del servicio:**
```ini
[Unit]
Description=Biblia Inteligente API
After=network.target

[Service]
User=tu-usuario
WorkingDirectory=/home/tu-usuario/biblia-inteligente/backend
Environment="PATH=/home/tu-usuario/biblia-inteligente/backend/venv/bin"
ExecStart=/home/tu-usuario/biblia-inteligente/backend/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000

[Install]
WantedBy=multi-user.target
```

```bash
# Inicia el servicio
sudo systemctl enable biblia-api
sudo systemctl start biblia-api

# Configura Nginx como reverse proxy
sudo apt install nginx
sudo nano /etc/nginx/sites-available/biblia-api
```

**Configuración Nginx:**
```nginx
server {
    listen 80;
    server_name tu-dominio.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

```bash
sudo ln -s /etc/nginx/sites-available/biblia-api /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### Frontend (React + Vite)

#### Opción 1: Vercel (Recomendado - Gratis)

1. Crea cuenta en [Vercel.com](https://vercel.com)

2. **Import Project** desde GitHub

3. Configuración:
   - **Framework Preset:** Vite
   - **Root Directory:** `frontend`
   - **Build Command:** `npm run build`
   - **Output Directory:** `dist`

4. Variables de entorno:
   ```
   VITE_API_URL=https://tu-backend-url.com
   ```

5. Deploy automático en cada push a `main`

#### Opción 2: Netlify (Gratis)

Similar a Vercel:

1. Conecta repo en [Netlify](https://netlify.com)

2. Configuración:
   - **Base directory:** `frontend`
   - **Build command:** `npm run build`
   - **Publish directory:** `frontend/dist`

3. Variables de entorno en Settings > Environment

#### Opción 3: GitHub Pages (Gratis)

```bash
cd frontend

# Añade al package.json:
"scripts": {
  "build": "tsc && vite build",
  "predeploy": "npm run build",
  "deploy": "gh-pages -d dist"
}

npm install --save-dev gh-pages

# Edita vite.config.ts:
export default defineConfig({
  base: '/biblia-inteligente/',
  // ...resto
})

# Deploy
npm run deploy
```

Habilita GitHub Pages en Settings > Pages > Source: `gh-pages` branch

## 🔐 Variables de Entorno en Producción

### Backend
```bash
OPENAI_API_KEY=sk-proj-...
USE_OLLAMA=false
PORT=8000
```

### Frontend
```bash
VITE_API_URL=https://api.tu-dominio.com
```

## 📊 Optimizaciones para Producción

### Backend

1. **Usa Gunicorn con workers:**
   ```bash
   pip install gunicorn
   gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
   ```

2. **Añade caché Redis** para consultas frecuentes

3. **Limita rate limiting** para evitar abuso

4. **Comprime respuestas** con gzip

### Frontend

1. **Optimiza el build:**
   ```bash
   npm run build
   # El output en dist/ estará optimizado
   ```

2. **CDN:** Usa Cloudflare para caché y DDoS protection

3. **Lazy loading** para páginas pesadas

4. **Service Worker** para PWA (opcional)

## 🔒 Seguridad

1. **HTTPS:** Usa Let's Encrypt para SSL gratis
2. **CORS:** Configura origins permitidos en FastAPI
3. **Rate Limiting:** Limita requests por IP
4. **API Keys:** Protege endpoints sensibles
5. **Sanitize Input:** Valida todos los inputs

## 📈 Monitoreo

### Backend

- **Logs:** Usa Sentry.io para errores
- **Métricas:** Prometheus + Grafana
- **Uptime:** UptimeRobot (gratis)

### Frontend

- **Analytics:** Plausible o Simple Analytics (privacy-friendly)
- **Error tracking:** Sentry.io

## 💰 Costos Estimados

### Opción Todo Gratis
- Backend: Railway.app (500 hrs/mes gratis)
- Frontend: Vercel (unlimited)
- IA: Ollama local o free tier OpenAI
- **Total: $0/mes**

### Opción Producción
- Backend: DigitalOcean Droplet ($6/mes)
- Frontend: Vercel Pro ($20/mes) - opcional
- IA: OpenAI Pay-as-you-go (~$5-20/mes)
- **Total: ~$11-46/mes**

## 🔄 CI/CD

Ejemplo de GitHub Actions:

```yaml
# .github/workflows/deploy.yml
name: Deploy

on:
  push:
    branches: [main]

jobs:
  backend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - run: |
          cd backend
          pip install -r requirements.txt
          # Pruebas
          pytest
      # Deploy a Railway/Render

  frontend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-node@v3
        with:
          node-version: '18'
      - run: |
          cd frontend
          npm ci
          npm run build
      # Deploy automático a Vercel
```

## 📱 PWA (Progressive Web App)

Para hacer la app instalable:

1. Añade `vite-plugin-pwa`:
   ```bash
   npm install -D vite-plugin-pwa
   ```

2. Configura en `vite.config.ts`:
   ```ts
   import { VitePWA } from 'vite-plugin-pwa'
   
   export default defineConfig({
     plugins: [
       react(),
       VitePWA({
         registerType: 'autoUpdate',
         manifest: {
           name: 'Biblia Inteligente',
           short_name: 'Biblia IA',
           theme_color: '#0ea5e9',
           icons: [/* ... */]
         }
       })
     ]
   })
   ```

## ✅ Checklist Pre-Deploy

- [ ] Datos de la Biblia generados
- [ ] Variables de entorno configuradas
- [ ] Tests pasando
- [ ] CORS configurado correctamente
- [ ] SSL/HTTPS habilitado
- [ ] Monitoreo configurado
- [ ] Backups automáticos (si aplica)
- [ ] Documentación actualizada

---

**¿Problemas con el deploy?** Abre un issue en GitHub.


