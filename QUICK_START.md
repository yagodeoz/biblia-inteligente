# 🚀 Guía de Inicio Rápido - Biblia Inteligente

Esta guía te llevará desde cero a tener la aplicación funcionando en menos de 10 minutos.

## Paso 1: Obtener el Archivo de la Biblia (2 min)

Necesitas el archivo USFX de la Biblia RVR1909.

### Opción A: Descarga desde eBible (recomendado)

1. Ve a: https://ebible.org/Scriptures/
2. Busca "Spanish Reina Valera 1909"
3. Descarga el archivo USFX
4. Guárdalo como `scripts/input/spaRV1909.usfx.xml`

### Opción B: GitHub BibleNLP

```bash
# Desde la raíz del proyecto
mkdir -p scripts/input
cd scripts/input
# Descarga desde el repo correspondiente
```

## Paso 2: Generar los Datos (1-2 min)

```bash
cd scripts
pip install lxml
python prepare_data.py
```

Verás algo como:
```
📖 Parseando spaRV1909.usfx.xml...
  📚 Procesando Génesis...
  📚 Procesando Éxodo...
  ...
✅ Parseados 31,102 versículos de 66 libros
💾 Escribiendo backend/app/data/bible_rvr1909.json...
✅ ¡Listo!
```

## Paso 3: Backend (2 min)

```bash
cd ../backend
pip install -r requirements.txt

# OPCIONAL: Configura IA
cp .env.example .env
# Edita .env y añade OPENAI_API_KEY=tu-key
# O deja USE_OLLAMA=true para usar Ollama local
```

Inicia el servidor:
```bash
uvicorn app.main:app --reload --port 8000
```

Abre http://localhost:8000/docs para ver la documentación de la API.

## Paso 4: Frontend (2 min)

En otra terminal:

```bash
cd frontend
npm install
npm run dev
```

Abre http://localhost:5173 en tu navegador.

## Paso 5: ¡Pruébalo! (3 min)

1. **Busca un versículo**: Ve a "Buscar" y escribe "amor"
2. **Genera una prédica**: Ve a "Prédicas", ingresa "fe" como tema
3. **Explora misterios**: Ve a "Misterios" y selecciona "Las Fiestas de Israel"

## 🎉 ¡Listo!

Ya tienes toda la aplicación funcionando. Ahora puedes:

- ✅ Buscar en toda la Biblia
- ✅ Generar prédicas con IA
- ✅ Explorar misterios bíblicos
- ✅ Analizar profecías

## Solución de Problemas

### El backend no carga datos
```bash
# Verifica que existan los archivos
ls backend/app/data/bible_split/
# Deberías ver Gen.json, Exod.json, etc.
```

### Error de IA
- Sin OpenAI: Las funciones de IA requerirán configuración
- Con Ollama: Asegúrate de que Ollama esté corriendo (`ollama serve`)

### Puerto ocupado
- Backend: Cambia el puerto con `--port 8001`
- Frontend: Edita `vite.config.ts` y cambia el puerto del server

## Comandos Útiles

```bash
# Backend
cd backend
uvicorn app.main:app --reload --port 8000

# Frontend
cd frontend
npm run dev

# Regenerar datos
cd scripts
python prepare_data.py

# Ver logs detallados del backend
uvicorn app.main:app --reload --log-level debug
```

## Siguiente Paso

Lee el [README.md](./README.md) completo para conocer todas las características y opciones de configuración.

---

**¿Problemas?** Abre un issue en GitHub con detalles del error.


