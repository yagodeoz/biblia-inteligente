# 📊 Scripts ETL - Biblia Inteligente

Este directorio contiene scripts para procesar archivos de la Biblia y generar los datos JSON necesarios para el backend.

## 📄 Archivos

- `prepare_data.py` - Script principal para convertir USFX a JSON
- `input/` - Coloca aquí los archivos fuente de la Biblia
- `requirements.txt` - Dependencias Python necesarias

## 🚀 Uso

### 1. Instalar Dependencias

```bash
pip install -r requirements.txt
```

### 2. Obtener el Archivo USFX

Coloca el archivo `spaRV1909.usfx.xml` en el directorio `input/`.

**Fuentes recomendadas:**
- eBible.org: https://ebible.org/Scriptures/
- BibleNLP: https://github.com/BibleNLP/ebible

### 3. Ejecutar el Script

```bash
python prepare_data.py
```

### 4. Verificar Salida

El script generará:
- `../backend/app/data/bible_rvr1909.json` - Archivo completo (~10MB)
- `../backend/app/data/bible_split/*.json` - 66 archivos por libro

## 📖 Formato USFX

USFX (Unified Standard Format XML) es un formato estándar para codificar texto bíblico en XML.

Ejemplo de estructura:
```xml
<usfx>
  <book id="Genesis">
    <c id="1"/>
    <v id="1">En el principio creó Dios...</v>
    <v id="2">Y la tierra estaba...</v>
  </book>
</usfx>
```

## 🔧 Personalización

### Parsear USFM en lugar de USFX

Si tienes archivos USFM (Unified Standard Format Markers), modifica el script:

```python
def parse_usfm(path: Path):
    # Lee línea por línea
    # Busca marcadores \id, \c, \v
    # Extrae el texto de los versículos
    pass
```

### Añadir Otras Traducciones

1. Obtén el archivo USFX de la traducción
2. Modifica `ES_NAMES` para los nombres en español (si aplica)
3. Ejecuta el script con el nuevo archivo
4. Los datos se guardarán con el mismo formato

### Validación de Datos

Añade validación después de parsear:

```python
def validate_bible_data(full: dict):
    assert len(full) > 30000, "Pocos versículos"
    assert "Gen.1.1" in full, "Falta Génesis 1:1"
    assert "Rev.22.21" in full, "Falta Apocalipsis 22:21"
    print("✅ Validación exitosa")
```

## 📊 Estadísticas

Biblia RVR1909 completa:
- **66 libros** (39 AT + 27 NT)
- **~31,102 versículos**
- **1,189 capítulos**
- **~10 MB** en JSON compacto

## 🐛 Solución de Problemas

### Error: No se encontró spaRV1909.usfx.xml

**Solución:** Coloca el archivo en `scripts/input/`

### Error: lxml no instalado

**Solución:**
```bash
pip install lxml
```

### Caracteres corruptos

**Solución:** Verifica que el archivo USFX esté en UTF-8:
```bash
file -I input/spaRV1909.usfx.xml
```

### Pocos versículos parseados

**Solución:** Verifica el formato del archivo USFX. Algunos archivos usan atributos diferentes (`code` en lugar de `id`).

## 📚 Recursos

- USFX Specification: https://ebible.org/usfx/
- USFM Documentation: https://ubsicap.github.io/usfm/
- eBible Downloads: https://ebible.org/Scriptures/

## 🔄 Actualizar Datos

Para regenerar los datos:

```bash
# Limpia datos antiguos
rm -rf ../backend/app/data/bible_split/
rm ../backend/app/data/bible_rvr1909.json

# Regenera
python prepare_data.py
```

---

**Nota:** Los archivos generados son grandes y están en `.gitignore`. Cada usuario debe generarlos localmente.


