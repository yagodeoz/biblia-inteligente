# 📖 Biblia Inteligente

Plataforma web para el estudio de la Biblia RVR1909 con capacidades de inteligencia artificial para generar prédicas, explorar misterios y analizar profecías.

## ✨ Características

- **🔍 Búsqueda Instantánea**: Busca cualquier palabra o frase en toda la Biblia
- **✝️ Generador de Prédicas**: Crea prédicas personalizadas basadas en temas bíblicos
- **🆓 IA 100% Gratuita**: Usa Ollama (local, sin costos) para generar contenido
- **📖 Usa Textos Reales**: Las prédicas se basan en versículos reales de tu base de datos
- **🔮 Explorador de Misterios**: Descubre el significado profundo de temas complejos
- **📜 Análisis de Profecías**: Estudia profecías con múltiples perspectivas interpretativas
- **🌓 Modo Oscuro**: Interfaz adaptable para lectura cómoda en cualquier momento
- **📱 App Móvil**: Compila para Android e iOS
- **🌍 Multi-Escritura**: Preparado para Torá, Corán, Talmud y más

## 🏗️ Arquitectura del Proyecto

```
biblia-inteligente/
├── backend/              # API FastAPI (Python 3.11+)
│   ├── app/
│   │   ├── main.py      # Punto de entrada
│   │   ├── routes/      # Endpoints de la API
│   │   ├── services/    # Lógica de negocio
│   │   ├── models/      # Modelos Pydantic
│   │   ├── utils/       # Utilidades (canon bíblico)
│   │   └── data/        # Datos de la Biblia (generados)
│   └── requirements.txt
│
├── frontend/            # React + Vite + Tailwind
│   ├── src/
│   │   ├── pages/      # Páginas de la aplicación
│   │   ├── components/ # Componentes reutilizables
│   │   ├── hooks/      # Custom hooks
│   │   ├── App.tsx
│   │   └── main.tsx
│   └── package.json
│
└── scripts/            # Scripts ETL
    ├── prepare_data.py # Genera JSON desde USFX
    └── input/         # Coloca aquí spaRV1909.usfx.xml
```

## 🚀 Inicio Rápido

### Prerrequisitos

- Python 3.11 o superior
- Node.js 18+ y npm
- Archivo USFX de la Biblia RVR1909 (ver [Obtener los Datos](#obtener-los-datos))

### 1. Clonar el Repositorio

```bash
git clone <tu-repo>
cd biblia-inteligente
```

### 2. Generar Datos de la Biblia

Primero necesitas obtener el archivo USFX de la Biblia RVR1909 y procesarlo:

```bash
# Coloca spaRV1909.usfx.xml en scripts/input/
# Luego ejecuta:
cd scripts
pip install -r requirements.txt
python prepare_data.py
```

Esto generará:
- `backend/app/data/bible_rvr1909.json` (archivo completo)
- `backend/app/data/bible_split/*.json` (66 archivos, uno por libro)

### 3. Configurar el Backend

```bash
cd backend
pip install -r requirements.txt

# Copia y configura las variables de entorno
cp .env.example .env
```

**Configuración de IA (100% GRATIS - Recomendado):**

**Opción A: Ollama (Gratis, Local, Recomendado) ⭐**
```bash
# 1. Instala Ollama desde https://ollama.ai/
curl -fsSL https://ollama.ai/install.sh | sh

# 2. Descarga un modelo (gratis, una sola vez)
ollama pull llama3.2

# 3. Inicia Ollama
ollama serve

# 4. En .env
USE_FREE_IA=true
OLLAMA_MODEL=llama3.2
```

**Opción B: OpenAI (De pago)**
```bash
# En .env
USE_FREE_IA=false
OPENAI_API_KEY=tu-api-key-aqui
```

Ver guía completa: `docs/FREE_AI_SETUP.md`

### 4. Iniciar el Backend

```bash
cd backend
uvicorn app.main:app --reload --port 8000
```

La API estará disponible en:
- **API**: http://localhost:8000
- **Documentación**: http://localhost:8000/docs
- **Redoc**: http://localhost:8000/redoc

### 5. Configurar e Iniciar el Frontend

```bash
cd frontend
npm install
npm run dev
```

La aplicación estará disponible en: http://localhost:5173

## 📚 Uso de la API

### Endpoints Principales

#### Obtener un Versículo
```bash
GET /bible/genesis/1/1
GET /bible/verse/Gen.1.1
```

#### Buscar en la Biblia
```bash
GET /search?q=amor&limit=50
```

#### Generar Prédica
```bash
POST /sermon?topic=fe&max_verses=7
```

#### Explorar Misterio
```bash
GET /mystery?theme=fiestas-judias
```

#### Analizar Profecía
```bash
GET /prophecy?topic=israel
```

Ver documentación completa en: http://localhost:8000/docs

## 🎨 Frontend - Páginas

- **Inicio** (`/`): Página principal con características y versículos del día
- **Buscar** (`/search`): Buscador de versículos
- **Prédicas** (`/sermon`): Generador de prédicas con IA
- **Misterios** (`/mysteries`): Explorador de temas profundos
- **Profecías** (`/prophecies`): Análisis de profecías bíblicas

## 🔧 Tecnologías

### Backend
- **FastAPI**: Framework web moderno y rápido
- **Pydantic**: Validación de datos
- **httpx**: Cliente HTTP async
- **lxml**: Parseo de XML (USFX)
- **python-dotenv**: Gestión de variables de entorno

### Frontend
- **React 18**: Biblioteca UI
- **TypeScript**: Tipado estático
- **Vite**: Build tool ultrarrápido
- **Tailwind CSS**: Framework de estilos utility-first
- **React Router**: Enrutamiento

### IA
- **OpenAI API** (GPT-4o-mini): Generación de contenido
- **Ollama** (alternativa local): LLama2 u otros modelos

## 📖 Obtener los Datos

Necesitas un archivo USFX de la Biblia RVR1909. Fuentes recomendadas:

1. **eBible.org**: https://ebible.org/
2. **BibleNLP**: https://github.com/BibleNLP/ebible
3. **Crosswire**: https://www.crosswire.org/

Coloca el archivo `spaRV1909.usfx.xml` en `scripts/input/` y ejecuta `prepare_data.py`.

### Formato Alternativo: USFM

Si tienes archivos USFM en lugar de USFX, puedes modificar `prepare_data.py` para parsear marcas `\id`, `\c`, `\v`.

## 🤝 Contribuir

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## ☁️ Deploy en la Nube (100% GRATIS)

Despliega tu backend en Render.com **sin costo**:

```bash
# Preparar para deploy
./scripts/deploy-free.sh

# Subir a GitHub
git remote add origin https://github.com/TU_USUARIO/biblia-inteligente.git
git push -u origin main

# Deploy en Render.com (5 minutos)
# Ve a: https://render.com/ y conecta tu repo
```

**Ver guía completa:** `docs/FREE_CLOUD_DEPLOY.md`

## 📱 App Móvil

La aplicación puede compilarse como app nativa para Android e iOS:

```bash
# Setup inicial
cd frontend
npm run mobile:setup

# Compilar para Android
npm run mobile:build:android

# Compilar para iOS (macOS)
npm run mobile:build:ios
```

Ver guía completa en `mobile/MOBILE_QUICK_START.md`

## 📝 Roadmap

- [x] **App Móvil (Android/iOS)** - ¡Completado! 🎉
- [ ] Búsqueda semántica con embeddings (FAISS)
- [ ] Más traducciones de la Biblia
- [ ] Comparador de versiones
- [ ] Sistema de notas y marcadores
- [ ] Plan de lectura personalizado
- [ ] Exportar prédicas a PDF
- [ ] Modo sin conexión (PWA)
- [ ] API de autenticación y usuario

## ⚠️ Disclaimers Importantes

### Sobre las Interpretaciones
- Las interpretaciones generadas por IA son informativas, no dogmáticas
- Las profecías se presentan desde múltiples perspectivas teológicas
- No se establecen fechas ni se afirman cumplimientos proféticos específicos
- Se recomienda el estudio personal y la guía pastoral para decisiones doctrinales

### Sobre la Biblia RVR1909
- Se usa la Reina-Valera 1909 por estar en dominio público
- Respeta las licencias de copyright si añades otras traducciones
- Este proyecto es para estudio personal y educativo

## 📄 Licencia

Este proyecto está bajo la licencia MIT. Ver `LICENSE` para más detalles.

## 🙏 Agradecimientos

- Biblia Reina-Valera 1909 (dominio público)
- Comunidades de código abierto de eBible y Crosswire
- OpenAI por su API
- Comunidad Ollama por modelos locales

---

**Desarrollado con ❤️ para el estudio bíblico enriquecido con IA**

¿Preguntas o problemas? Abre un issue en GitHub.


