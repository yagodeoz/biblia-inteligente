# 📋 Comandos Útiles - Biblia Inteligente

Referencia rápida de comandos para desarrollo y mantenimiento del proyecto.

## 🚀 Inicio Rápido (Primera vez)

```bash
# 1. Generar datos de la Biblia (solo una vez)
cd scripts
pip install lxml
python prepare_data.py

# 2. Backend
cd ../backend
pip install -r requirements.txt
cp .env.example .env
# Edita .env con tu OPENAI_API_KEY
uvicorn app.main:app --reload --port 8000

# 3. Frontend (en otra terminal)
cd frontend
npm install
npm run dev
```

## 🔧 Desarrollo

### Backend (Python/FastAPI)

```bash
# Iniciar servidor de desarrollo
cd backend
uvicorn app.main:app --reload --port 8000

# Iniciar con logs detallados
uvicorn app.main:app --reload --log-level debug

# Ver documentación de la API
# http://localhost:8000/docs

# Verificar estado
curl http://localhost:8000/health

# Probar endpoint
curl http://localhost:8000/bible/genesis/1/1
```

### Frontend (React/Vite)

```bash
# Iniciar servidor de desarrollo
cd frontend
npm run dev

# Build para producción
npm run build

# Preview del build
npm run preview

# Linting
npm run lint
```

### Scripts ETL

```bash
# Generar/regenerar datos
cd scripts
python prepare_data.py

# Limpiar datos antiguos
rm -rf ../backend/app/data/bible_split/
rm ../backend/app/data/bible_rvr1909.json

# Regenerar
python prepare_data.py
```

## 📦 Gestión de Dependencias

### Backend

```bash
cd backend

# Instalar dependencias
pip install -r requirements.txt

# Actualizar dependencias
pip install --upgrade -r requirements.txt

# Ver dependencias instaladas
pip list

# Crear virtual environment (opcional)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# o
venv\Scripts\activate  # Windows
```

### Frontend

```bash
cd frontend

# Instalar dependencias
npm install

# Actualizar dependencias
npm update

# Ver dependencias desactualizadas
npm outdated

# Agregar nueva dependencia
npm install nombre-paquete

# Agregar dependencia de desarrollo
npm install -D nombre-paquete
```

## 🧪 Testing

### Backend

```bash
cd backend

# Correr tests (cuando estén implementados)
pytest

# Con cobertura
pytest --cov=app

# Test específico
pytest tests/test_bible_service.py
```

### Frontend

```bash
cd frontend

# Correr tests
npm test

# Con cobertura
npm test -- --coverage

# E2E tests (si se implementan)
npm run test:e2e
```

## 🐛 Debug

### Backend

```bash
# Ver logs en tiempo real
tail -f backend/app.log

# Iniciar con debugger
python -m pdb backend/app/main.py

# Verificar imports
cd backend
python -c "from app.main import app; print('OK')"
```

### Frontend

```bash
# Limpiar caché
rm -rf frontend/node_modules
rm frontend/package-lock.json
npm install

# Verificar build
npm run build
ls -lh frontend/dist/
```

## 🔍 Inspección de Datos

```bash
# Ver estructura de la Biblia
cd backend/app/data

# Contar versículos
cat bible_rvr1909.json | grep -o "chapter" | wc -l

# Ver libros disponibles
ls bible_split/

# Ver primeros versículos de Génesis
head -n 20 bible_split/Gen.json | jq .
```

## 🌐 Red y Puertos

```bash
# Ver qué está usando el puerto 8000
lsof -i :8000

# Matar proceso en puerto 8000
kill -9 $(lsof -t -i:8000)

# Ver qué está usando el puerto 5173
lsof -i :5173

# Probar conectividad
curl http://localhost:8000/health
curl http://localhost:5173
```

## 📊 Performance

### Backend

```bash
# Ver memoria usada por el proceso
ps aux | grep uvicorn

# Probar con múltiples workers
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker

# Benchmark simple
ab -n 1000 -c 10 http://localhost:8000/bible/genesis/1/1
```

### Frontend

```bash
# Analizar tamaño del bundle
cd frontend
npm run build
du -sh dist/*

# Lighthouse audit
lighthouse http://localhost:5173 --view
```

## 🔐 Seguridad

```bash
# Escanear vulnerabilidades en Python
cd backend
pip install safety
safety check

# Escanear vulnerabilidades en Node
cd frontend
npm audit

# Arreglar automáticamente
npm audit fix
```

## 🧹 Limpieza

```bash
# Limpiar todo el proyecto
# Backend
cd backend
find . -type d -name "__pycache__" -exec rm -r {} +
find . -type f -name "*.pyc" -delete
rm -rf venv/

# Frontend
cd frontend
rm -rf node_modules/
rm -rf dist/
rm package-lock.json

# Datos generados (¡cuidado! tendrás que regenerar)
rm -rf backend/app/data/bible_split/
rm backend/app/data/bible_rvr1909.json
```

## 📤 Git

```bash
# Ver estado
git status

# Commit
git add .
git commit -m "feat: añade nueva funcionalidad"

# Push
git push origin main

# Ver diferencias
git diff

# Ver historial
git log --oneline --graph --all
```

## 🚀 Deploy

```bash
# Backend a Railway
railway up

# Frontend a Vercel
cd frontend
vercel --prod

# Build completo
npm run build:frontend
# Luego sube dist/ a tu servidor
```

## 🔄 Mantenimiento

```bash
# Backup de datos
tar -czf bible-data-backup.tar.gz backend/app/data/

# Restaurar backup
tar -xzf bible-data-backup.tar.gz

# Ver tamaño del proyecto
du -sh .
du -sh backend/app/data/

# Actualizar todo el proyecto
git pull
cd backend && pip install -r requirements.txt
cd ../frontend && npm install
```

## 📱 Comandos Móvil

### Setup Inicial (una vez)

```bash
cd frontend
npm run mobile:setup
```

### Compilación Android

```bash
cd frontend

# APK debug (para testing)
npm run mobile:build:android

# APK release (para distribución)
npm run mobile:build:android:release

# Abrir en Android Studio
npm run mobile:android

# Ejecutar en dispositivo/emulador
npm run mobile:run:android
```

### Compilación iOS (macOS)

```bash
cd frontend

# Build para simulador
npm run mobile:build:ios

# Abrir en Xcode
npm run mobile:ios

# Ejecutar en simulador
npm run mobile:run:ios
```

### Desarrollo Móvil

```bash
# Sincronizar cambios (después de editar React)
npm run mobile:sync

# Ver logs de Android
adb logcat | grep -i biblia

# Ver logs de iOS
xcrun simctl spawn booted log stream --predicate 'processImagePath endswith "App"'

# Lista dispositivos Android conectados
adb devices

# Lista simuladores iOS
xcrun simctl list devices

# Instalar APK manualmente
adb install frontend/android/app/build/outputs/apk/debug/app-debug.apk
```

## 💡 Tips

```bash
# Alias útiles (añade a ~/.bashrc o ~/.zshrc)
alias bible-backend="cd ~/proyectos/proyectoBibliaIA/backend && source venv/bin/activate && uvicorn app.main:app --reload"
alias bible-frontend="cd ~/proyectos/proyectoBibliaIA/frontend && npm run dev"
alias bible-data="cd ~/proyectos/proyectoBibliaIA/scripts && python prepare_data.py"
alias bible-mobile-android="cd ~/proyectos/proyectoBibliaIA/frontend && npm run mobile:build:android"
alias bible-mobile-ios="cd ~/proyectos/proyectoBibliaIA/frontend && npm run mobile:build:ios"

# Luego solo ejecuta:
bible-backend
bible-frontend
bible-data
bible-mobile-android
bible-mobile-ios
```

---

**Comando favorito faltante?** Abre un PR y añádelo!


