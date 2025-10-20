# 🆓 Configuración de IA Gratuita - Sin Costos

Esta guía te muestra cómo usar **IA completamente gratis** para generar prédicas, sin pagar por APIs como OpenAI.

## 🎯 Modelos Gratuitos Disponibles

### 1. Ollama (Recomendado) ⭐

**100% Gratis • Local • Privado • Rápido**

#### Instalación

**macOS / Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

**Windows:**
Descarga desde: https://ollama.ai/download

#### Modelos Recomendados

```bash
# Llama 3.2 (Mejor para español, 3GB)
ollama pull llama3.2

# Mistral (Muy bueno, 4GB)
ollama pull mistral

# Phi-3 (Rápido, 2GB)
ollama pull phi3

# Gemma (De Google, 5GB)
ollama pull gemma:7b

# Llama 2 (Estable, 4GB)
ollama pull llama2
```

#### Uso

```bash
# Iniciar Ollama (se queda corriendo en background)
ollama serve

# Probar el modelo
ollama run llama3.2
>>> Hola, genera una prédica sobre el amor
```

#### Configuración en el Backend

En `backend/.env`:
```bash
USE_FREE_IA=true
FREE_IA_BACKEND=ollama
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2
```

### 2. LM Studio

**100% Gratis • Interfaz gráfica • Fácil de usar**

#### Instalación

Descarga desde: https://lmstudio.ai/

1. Instala LM Studio
2. Descarga un modelo desde la interfaz (Llama 3.2, Mistral, etc.)
3. Inicia el servidor local (botón "Start Server")

#### Configuración en el Backend

En `backend/.env`:
```bash
USE_FREE_IA=true
FREE_IA_BACKEND=lmstudio
LMSTUDIO_URL=http://localhost:1234
```

### 3. GPT4All (Alternativa)

**100% Gratis • Desktop app • Sin internet**

Descarga: https://gpt4all.io/

Incluye servidor API similar a Ollama.

## 🚀 Inicio Rápido (5 minutos)

### Paso 1: Instalar Ollama

```bash
# macOS/Linux
curl -fsSL https://ollama.ai/install.sh | sh

# Windows: descargar desde ollama.ai
```

### Paso 2: Descargar Modelo

```bash
ollama pull llama3.2
```

Espera ~5 minutos (descarga 3GB una sola vez)

### Paso 3: Iniciar Ollama

```bash
ollama serve
```

Déjalo corriendo en background.

### Paso 4: Configurar Backend

```bash
cd backend
cp .env.example .env
```

Edita `.env`:
```bash
USE_FREE_IA=true
OLLAMA_MODEL=llama3.2
```

### Paso 5: Iniciar Backend

```bash
uvicorn app.main:app --reload --port 8000
```

### Paso 6: ¡Probar!

```bash
curl -X POST "http://localhost:8000/sermon?topic=amor&max_verses=5"
```

¡La prédica se genera gratis con tu modelo local!

## 📊 Comparación de Modelos

| Modelo | Tamaño | Velocidad | Calidad | Español | Recomendado |
|--------|--------|-----------|---------|---------|-------------|
| **Llama 3.2** | 3GB | ⚡⚡⚡ | ⭐⭐⭐⭐⭐ | ✅ Excelente | **SÍ** |
| Mistral | 4GB | ⚡⚡⚡ | ⭐⭐⭐⭐ | ✅ Muy bueno | **SÍ** |
| Phi-3 | 2GB | ⚡⚡⚡⚡ | ⭐⭐⭐ | ✅ Bueno | Para PC lentas |
| Gemma 7B | 5GB | ⚡⚡ | ⭐⭐⭐⭐ | ✅ Bueno | Si tienes RAM |
| Llama 2 | 4GB | ⚡⚡⚡ | ⭐⭐⭐⭐ | ✅ Bueno | Alternativa |

## 💻 Requisitos del Sistema

### Mínimos (Modelos pequeños: Phi-3, Llama 3.2)
- **RAM**: 8 GB
- **Disco**: 5 GB libres
- **CPU**: Cualquier procesador moderno

### Recomendados (Modelos grandes: Mistral, Gemma)
- **RAM**: 16 GB
- **Disco**: 10 GB libres
- **CPU**: 8 cores o más
- **GPU**: Opcional (acelera mucho si tienes NVIDIA)

## 🔧 Configuración Avanzada

### Usar GPU (Mucho más rápido)

Ollama detecta automáticamente tu GPU NVIDIA/AMD/Apple Silicon.

Para verificar:
```bash
ollama run llama3.2
# Verás "Using GPU" si está activa
```

### Ajustar Temperatura

En el código `free_ia_service.py`:
```python
"options": {
    "temperature": 0.7,  # 0.0 = preciso, 1.0 = creativo
    "num_predict": 2000  # Más tokens = respuestas más largas
}
```

### Múltiples Modelos

Descarga varios y cambia según necesites:

```bash
# Descargar varios
ollama pull llama3.2
ollama pull mistral
ollama pull phi3

# Cambiar modelo en .env
OLLAMA_MODEL=mistral
```

## 📝 Ejemplos de Uso

### Generar Prédica

```bash
curl -X POST "http://localhost:8000/sermon?topic=fe&max_verses=7"
```

### Explorar Misterio

```bash
curl "http://localhost:8000/mystery?theme=tabernaculo"
```

### Análisis Profético

```bash
curl "http://localhost:8000/prophecy?topic=segunda-venida"
```

## 🆚 Ollama vs OpenAI

| Característica | Ollama | OpenAI GPT-4 |
|---------------|--------|--------------|
| **Costo** | 🆓 Gratis | 💰 $0.01-0.03 por petición |
| **Privacidad** | ✅ 100% Local | ❌ Enviado a servidores |
| **Internet** | ❌ No necesario | ✅ Requerido |
| **Velocidad** | ⚡ Depende de tu PC | ⚡⚡⚡ Rápido |
| **Calidad** | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Límites** | ∞ Ilimitado | 💳 Según tu plan |

## 🌍 Soporte para Otras Escrituras

El sistema está preparado para múltiples escrituras:

### Torá

```python
# En sermon.py, mystery.py, prophecy.py
scripture_name="Torá"
```

### Corán

```python
scripture_name="Corán"
```

### Talmud

```python
scripture_name="Talmud"
```

Para añadir otras escrituras, solo necesitas:
1. Añadir los textos a la base de datos JSON
2. Actualizar `canon.py` con los libros
3. El mismo sistema de IA funciona automáticamente

## 🐛 Troubleshooting

### "Connection refused" a Ollama

**Solución:**
```bash
# Asegúrate de que Ollama esté corriendo
ollama serve

# En otra terminal
ollama list  # Ver modelos instalados
```

### Respuestas muy lentas

**Soluciones:**
1. Usa un modelo más pequeño: `phi3` o `llama3.2`
2. Reduce `num_predict` en el código
3. Cierra otras aplicaciones pesadas
4. Considera usar GPU si tienes

### Modelo no encontrado

```bash
# Lista modelos disponibles
ollama list

# Descarga el que necesites
ollama pull llama3.2
```

### Out of Memory

**Soluciones:**
1. Usa modelo más pequeño (Phi-3: 2GB)
2. Cierra otras aplicaciones
3. Reinicia tu computadora
4. Considera actualizar RAM

### Respuestas en inglés

Asegúrate de que el prompt esté en español y el modelo soporte español bien (Llama 3.2 es el mejor).

## 💡 Tips Pro

1. **Deja Ollama corriendo**: Inícialo al arrancar tu PC
2. **Descarga múltiples modelos**: Prueba cuál te gusta más
3. **Ajusta temperatura**: 0.7 para predicción, 0.3 para precisión
4. **Usa GPU**: Si tienes, la velocidad mejora 5-10x
5. **Versículos reales**: El sistema usa textos de tu BD, no inventa

## 🎉 Ventajas de IA Gratuita

✅ **$0 de costo** - Completamente gratis
✅ **Privacidad** - Todo local, nada va a internet
✅ **Sin límites** - Genera infinitas prédicas
✅ **Offline** - Funciona sin internet
✅ **Personalizable** - Ajusta el modelo a tu gusto
✅ **Multiidioma** - Español, inglés, etc.
✅ **Open Source** - Modelos auditables

## 📚 Recursos

- **Ollama**: https://ollama.ai/
- **LM Studio**: https://lmstudio.ai/
- **GPT4All**: https://gpt4all.io/
- **Modelos**: https://ollama.ai/library
- **Guía Ollama**: https://github.com/ollama/ollama

## 🔄 Actualizar Ollama

```bash
# macOS/Linux
curl -fsSL https://ollama.ai/install.sh | sh

# O descarga nueva versión de ollama.ai
```

## ✨ Resultado Final

Con esta configuración tendrás:

- 🆓 **IA 100% gratis** sin costos recurrentes
- 📖 **Prédicas basadas en textos reales** de tu base de datos
- 🔒 **Privacidad total** - nada sale de tu servidor
- ⚡ **Velocidad** - respuestas en segundos
- ♾️ **Sin límites** - genera todo lo que quieras

---

**¿Preguntas?** Abre un issue en GitHub o consulta la documentación de Ollama.

🎉 **¡Disfruta de IA gratuita y poderosa para tus prédicas!**

