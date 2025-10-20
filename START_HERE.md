# 🚀 COMIENZA AQUÍ - Biblia Inteligente

**¡Bienvenido!** Este proyecto es una plataforma completa para el estudio de la Biblia con IA.

## 📖 ¿Qué incluye este proyecto?

✅ **Backend API** (FastAPI + Python) - Servidor con toda la Biblia RVR1909
✅ **Frontend Web** (React + Vite + Tailwind) - Interfaz moderna y responsive  
✅ **App Móvil** (Android/iOS vía Capacitor) - App nativa desde el mismo código
✅ **Scripts ETL** - Procesa archivos USFX a JSON
✅ **IA Integrada** - OpenAI o Ollama para prédicas, misterios y profecías

## 🎯 Elige tu camino

### 🖥️ Solo quiero la Web App

1. Lee: `QUICK_START.md`
2. Tiempo: ~10 minutos
3. Resultado: App web funcionando en http://localhost:5173

### 📱 Quiero la App Móvil

1. Lee: `mobile/MOBILE_QUICK_START.md`
2. Tiempo: ~15 minutos
3. Resultado: APK instalable en tu Android o iOS

### 🚀 Quiero desplegarlo en Internet

1. Lee: `DEPLOYMENT.md`
2. Opciones: Railway, Vercel, VPS, etc.
3. Resultado: App en producción con dominio propio

### 🤝 Quiero contribuir al proyecto

1. Lee: `CONTRIBUTING.md`
2. Haz fork, crea rama, PR
3. Revisa roadmap en README.md

## 📋 Documentación Completa

```
START_HERE.md           ← ESTÁS AQUÍ 
│
├─ QUICK_START.md       → Inicio rápido web (10 min)
├─ README.md            → Documentación principal
├─ PROJECT_SUMMARY.md   → Resumen técnico completo
│
├─ mobile/
│  ├─ MOBILE_QUICK_START.md  → App móvil (15 min)
│  └─ README.md              → Guía completa móvil
│
├─ DEPLOYMENT.md        → Deploy en producción
├─ CONTRIBUTING.md      → Cómo contribuir
├─ COMMANDS.md          → Referencia de comandos
└─ MOBILE_SUMMARY.md    → Resumen de compilación móvil
```

## 🏗️ Arquitectura en 1 minuto

```
┌─────────────────┐
│  Frontend Web   │  React + Vite + Tailwind
│  (Puerto 5173)  │  → Interfaz de usuario
└────────┬────────┘
         │ API REST
         ↓
┌─────────────────┐
│  Backend API    │  FastAPI + Python
│  (Puerto 8000)  │  → Lógica + Biblia + IA
└────────┬────────┘
         │
    ┌────┴─────┐
    ↓          ↓
┌────────┐  ┌─────┐
│ Biblia │  │ IA  │
│  JSON  │  │ API │  OpenAI o Ollama
└────────┘  └─────┘

        ↓ Compilación móvil (Capacitor)
        
┌─────────────────┐
│   App Móvil     │  Android / iOS
│  (APK/IPA)      │  → Mismo código React
└─────────────────┘
```

## ⚡ Comandos Esenciales

```bash
# 🔨 SETUP (primera vez)

# 1. Genera datos de la Biblia
cd scripts
pip install lxml
python prepare_data.py

# 2. Backend
cd ../backend
pip install -r requirements.txt
cp .env.example .env  # Edita con tu OPENAI_API_KEY
uvicorn app.main:app --reload --port 8000

# 3. Frontend (en otra terminal)
cd frontend
npm install
npm run dev

# 4. Mobile (opcional)
cd frontend
npm run mobile:setup
npm run mobile:build:android
```

## 📱 Apps Generadas

### Web
- URL: http://localhost:5173
- Funciona en cualquier navegador
- Responsive (mobile, tablet, desktop)

### Móvil  
- Android: `frontend/android/app/build/outputs/apk/`
- iOS: Build en Xcode
- Mismo código, builds nativos

## 🎨 Características Principales

🔍 **Búsqueda** - Busca en toda la Biblia RVR1909
✝️ **Prédicas** - Genera prédicas con IA sobre cualquier tema
🔮 **Misterios** - Explora temas profundos (fiestas judías, tabernáculo, etc.)
📜 **Profecías** - Análisis profético con múltiples perspectivas
🌓 **Modo Oscuro** - UI adaptable
📱 **App Móvil** - Android e iOS nativos

## 🛠️ Stack Tecnológico

**Backend:**
- FastAPI (Python 3.11+)
- OpenAI / Ollama
- Biblia RVR1909 (dominio público)

**Frontend:**
- React 18 + TypeScript
- Vite (build ultrarrápido)
- Tailwind CSS

**Móvil:**
- Capacitor (web → nativo)
- Android Studio / Xcode

## ❓ FAQ Rápido

**P: ¿Necesito cuenta de OpenAI?**  
R: Opcional. Puedes usar Ollama (gratis, local) o dejar IA deshabilitada.

**P: ¿Cuánto pesa la Biblia en JSON?**  
R: ~10 MB completa (31,102 versículos)

**P: ¿Funciona sin internet?**  
R: Backend sí (carga JSON local). IA necesita conexión.

**P: ¿Puedo añadir otras traducciones?**  
R: Sí, respetando licencias. RVR1909 es dominio público.

**P: ¿App móvil requiere Mac para iOS?**  
R: Sí, iOS solo se compila en macOS con Xcode.

**P: ¿Cuánto cuesta publicar en stores?**  
R: Play Store: $25 única vez. App Store: $99/año.

## 🚨 Importante Antes de Empezar

1. **Archivo USFX**: Necesitas `spaRV1909.usfx.xml` en `scripts/input/`
   - Descarga de: https://ebible.org/ o https://github.com/BibleNLP/ebible
   
2. **IA Gratuita (Recomendado)** ⭐: Usa Ollama - 100% gratis
   ```bash
   curl -fsSL https://ollama.ai/install.sh | sh
   ollama pull llama3.2
   ollama serve
   ```
   - Sin costos, completamente local
   - Genera prédicas usando textos reales de tu BD
   - Ver guía: `docs/FREE_AI_SETUP.md`
   
3. **Alternativa (De pago)**: OpenAI si prefieres
   - API Key: https://platform.openai.com/api-keys
   - ~$0.03 por prédica

4. **Backend primero**: Genera datos antes de iniciar frontend

5. **Puerto 8000**: El backend debe estar en puerto 8000 (hardcoded en frontend)

## 🎯 Próximos Pasos

1. ✅ Lee `QUICK_START.md` para empezar
2. ✅ Genera los datos de la Biblia
3. ✅ Inicia backend y frontend
4. ✅ ¡Prueba la app!
5. ✅ (Opcional) Compila para móvil
6. ✅ (Opcional) Despliega en producción

## 💬 ¿Necesitas Ayuda?

- 📖 Lee la documentación relevante (ver lista arriba)
- 🐛 Revisa sección "Troubleshooting" en cada guía
- 💡 Busca en COMMANDS.md por comandos específicos
- 🤝 Abre un issue en GitHub

## 🎉 ¡Empecemos!

```bash
# Tu primer comando:
cd scripts
python prepare_data.py
```

**¡Suerte! 🚀 Estarás explorando la Biblia con IA en menos de 15 minutos.**

---

📖 **Biblia Inteligente** - Desarrollado con ❤️ para el estudio bíblico enriquecido con IA

