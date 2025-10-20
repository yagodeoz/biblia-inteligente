# 🆓 Deploy Backend GRATIS - Resumen Ejecutivo

## ✨ Lo que Acabas de Obtener

He configurado tu proyecto para que puedas desplegarlo **100% GRATIS** en la nube.

### 📁 Archivos Creados

```
Configuración para Render.com (GRATIS):
├── render.yaml                    ⭐ Config automático
├── Procfile                       ⭐ Comando de inicio
├── Dockerfile                     ⭐ Para otros proveedores
└── .dockerignore                  Optimización

Documentación:
├── docs/FREE_CLOUD_DEPLOY.md      📖 Guía completa paso a paso
├── docs/DEPLOY_QUICKSTART.md      ⚡ Inicio rápido
└── docs/BACKEND_CLOUD_DEPLOY.md   🌐 Todas las opciones

Scripts:
├── scripts/deploy-free.sh         🤖 Automatiza la preparación
└── .github/workflows/keep-alive.yml 🔄 Evita que se duerma (opcional)
```

## 🎯 Mejor Opción: Render.com

**100% Gratis • Sin Tarjeta • 5 Minutos**

| Característica | Render Free |
|----------------|-------------|
| **Costo** | $0/mes |
| **Tarjeta** | No requerida |
| **RAM** | 512MB |
| **Disco** | 100GB |
| **SSL** | ✅ Incluido |
| **Limitación** | Se duerme después de 15 min sin uso |

## 🚀 Deploy en 3 Pasos (5 minutos)

### 1️⃣ Preparar (2 minutos)

```bash
cd /Users/bsegovia/proyectos/proyectoBibliaIA

# Ejecutar script automático
./scripts/deploy-free.sh
```

Este script:
- ✅ Genera datos de la Biblia
- ✅ Verifica configuración
- ✅ Prepara Git
- ✅ Te muestra los siguientes pasos

### 2️⃣ Subir a GitHub (2 minutos)

```bash
# Crear repo en GitHub
# Ve a: https://github.com/new
# Nombre: biblia-inteligente

# Conectar y subir
git remote add origin https://github.com/TU_USUARIO/biblia-inteligente.git
git branch -M main
git push -u origin main
```

### 3️⃣ Deploy en Render (1 minuto)

1. Ve a https://render.com/
2. **Sign Up** con GitHub (sin tarjeta)
3. **New** → **Web Service**
4. Conecta repo `biblia-inteligente`
5. Render detecta `render.yaml` automáticamente
6. **Create Web Service**

¡Listo! Tu API estará en: `https://biblia-inteligente-api.onrender.com`

## 🎨 Arquitectura Gratis Completa

```
┌─────────────────────────────────────────┐
│  Frontend (Vercel/Netlify)   - GRATIS  │
│  https://tu-app.vercel.app              │
└──────────────┬──────────────────────────┘
               │ API REST
               ↓
┌─────────────────────────────────────────┐
│  Backend (Render.com)        - GRATIS  │
│  https://tu-api.onrender.com            │
│                                          │
│  • Biblia RVR1909 completa              │
│  • Búsqueda de versículos               │
│  • API REST                             │
│  • SSL automático                       │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│  IA (Tu PC con Ollama)       - GRATIS  │
│  http://localhost:8000                  │
│                                          │
│  • Generación de prédicas               │
│  • Análisis con IA                      │
│  • 100% local                           │
└─────────────────────────────────────────┘

💰 COSTO TOTAL: $0/mes
```

## 💡 Configuración Híbrida (Recomendado)

**Opción A: Backend sin IA (100% nube, gratis)**

```env
# En Render
USE_FREE_IA=false
# No configurar OPENAI_API_KEY
```

Tendrás:
- ✅ Búsqueda de versículos
- ✅ Consulta de libros
- ✅ API completa
- ❌ Sin generación de prédicas

**Opción B: Backend + IA local (híbrido, gratis)**

```typescript
// Frontend
const API_BIBLE = 'https://tu-api.onrender.com';  // Nube (búsquedas)
const API_AI = 'http://localhost:8000';            // Local (prédicas)
```

Tendrás:
- ✅ Búsqueda en nube (siempre disponible)
- ✅ Prédicas con Ollama local (cuando tu PC esté encendida)
- ✅ 100% gratis

## 📊 Comparación de Opciones Gratuitas

| Plataforma | Setup | Sleep | SSL | Recomendado |
|------------|-------|-------|-----|-------------|
| **Render.com** | ⭐ Muy fácil | 15 min | ✅ | **SÍ** |
| Railway | ⭐⭐ Fácil | No | ✅ | Requiere tarjeta |
| Fly.io | ⭐⭐⭐ Medio | No | ✅ | Requiere tarjeta |
| Vercel | ⭐ Muy fácil | No | ✅ | Solo frontend |

## ⏰ Sobre el "Sleep"

Render plan gratuito se duerme después de 15 minutos sin uso.

**¿Qué significa?**
- Primera petición: ~30 segundos (despertando)
- Siguientes: instantáneas
- Vuelve a dormir después de 15 min

**Soluciones:**
1. No hacer nada (es aceptable para desarrollo/demo)
2. Usar GitHub Action keep-alive (incluido)
3. Actualizar a plan paid ($7/mes) sin sleep

## 🎯 URLs que Obtendrás

```
Backend API:
https://biblia-inteligente-api.onrender.com

Documentación:
https://biblia-inteligente-api.onrender.com/docs

Health Check:
https://biblia-inteligente-api.onrender.com/health

Ejemplo de uso:
https://biblia-inteligente-api.onrender.com/bible/genesis/1/1
```

## 🔄 Mantener Activo (Opcional)

He incluido un GitHub Action que hace ping cada 14 minutos:

```
.github/workflows/keep-alive.yml
```

Edita la URL dentro del archivo y comittea. GitHub ejecutará automáticamente.

## 💰 Costos Reales

```
Backend (Render Free):       $0
Frontend (Vercel):           $0
Base de datos (JSON local):  $0
IA (Ollama local):           $0
SSL/HTTPS:                   $0
Dominio personalizado:       $0 (puedes usar el de Render)
────────────────────────────────
TOTAL:                       $0/mes 🎉
```

## 🚀 Pasos Siguientes

### Ahora Mismo:

```bash
# 1. Ejecutar script de preparación
./scripts/deploy-free.sh

# 2. Seguir instrucciones en pantalla
# 3. Deploy en Render
# 4. ¡Listo!
```

### Después del Deploy:

```bash
# Actualizar frontend con la URL del backend
# frontend/src/hooks/useApi.ts
const API_BASE_URL = 'https://tu-api.onrender.com';

# Deploy frontend en Vercel (también gratis)
cd frontend
npm install -g vercel
vercel --prod
```

## 📚 Documentación Completa

- **Inicio Rápido**: `docs/FREE_CLOUD_DEPLOY.md`
- **Paso a Paso**: `docs/DEPLOY_QUICKSTART.md`
- **Todas las opciones**: `docs/BACKEND_CLOUD_DEPLOY.md`

## 🐛 Solución de Problemas

### "Build failed"
```bash
# Verifica que tengas los datos generados
ls backend/app/data/bible_split/
# Deberías ver Gen.json, Exod.json, etc.
```

### "App se duerme"
```bash
# Es normal en plan gratuito
# Usa GitHub Action keep-alive.yml para evitarlo
```

### "No hay IA"
```bash
# Si no configuraste OpenAI, la IA no funcionará
# Usa Ollama local en tu PC para prédicas
```

## ✨ Ventajas del Setup Gratuito

✅ **$0 de costo** - Completamente gratis
✅ **Sin tarjeta** - No requiere información de pago
✅ **SSL incluido** - HTTPS automático
✅ **Deploy automático** - Push y actualiza solo
✅ **Escalable** - Puedes upgrade cuando quieras
✅ **Profesional** - URL decente y confiable

## 🎉 ¡A Despegar!

Tu backend está listo para la nube **sin gastar un centavo**.

**Ejecuta ahora:**

```bash
./scripts/deploy-free.sh
```

Y sigue las instrucciones. ¡En 5 minutos tendrás tu API en la nube!

---

**¿Dudas?** Lee `docs/FREE_CLOUD_DEPLOY.md` (guía completa con screenshots)

