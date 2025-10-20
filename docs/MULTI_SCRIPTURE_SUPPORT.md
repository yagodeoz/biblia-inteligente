# 📚 Soporte Multi-Escrituras - Torá, Corán, Talmud, etc.

Esta guía explica cómo añadir otras escrituras sagradas además de la Biblia RVR1909.

## 🎯 Escrituras Soportables

- ✅ **Biblia** (ya implementada: RVR1909)
- ➕ **Torá** (Pentateuco hebreo)
- ➕ **Talmud** (comentarios rabínicos)
- ➕ **Corán** (escritura islámica)
- ➕ **Bhagavad Gita** (hinduismo)
- ➕ **Dhammapada** (budismo)
- ➕ **Cualquier texto sagrado** con estructura similar

## 🏗️ Arquitectura Multi-Escritura

El sistema está diseñado para ser **agnóstico a la escritura**:

```
Backend
├── data/
│   ├── biblia_rvr1909.json       # Biblia
│   ├── tora_spanish.json         # Torá
│   ├── coran_spanish.json        # Corán
│   └── talmud_spanish.json       # Talmud
├── utils/
│   ├── canon_biblia.py          # Canon bíblico
│   ├── canon_tora.py            # Canon Torá
│   ├── canon_coran.py           # Canon Corán
│   └── canon_talmud.py          # Canon Talmud
└── services/
    └── scripture_service.py      # Servicio genérico
```

## 📖 Añadir la Torá

### 1. Obtener el Texto

Fuentes de Torá en español:
- **Mechon Mamre**: http://www.mechon-mamre.org/
- **Sefaria**: https://www.sefaria.org/
- **Torah Sefer**: Varias ediciones disponibles

### 2. Crear Canon de la Torá

```python
# backend/app/utils/canon_tora.py

TORA_BOOKS = [
    {"osis": "Gen", "hebreo": "בראשית", "es": "Génesis (Bereshit)"},
    {"osis": "Exod", "hebreo": "שמות", "es": "Éxodo (Shemot)"},
    {"osis": "Lev", "hebreo": "ויקרא", "es": "Levítico (Vayikra)"},
    {"osis": "Num", "hebreo": "במדבר", "es": "Números (Bamidbar)"},
    {"osis": "Deut", "hebreo": "דברים", "es": "Deuteronomio (Devarim)"}
]

# Parashiot (porciones semanales)
PARASHIOT = [
    {"name": "Bereshit", "book": "Gen", "chapters": "1-6"},
    {"name": "Noach", "book": "Gen", "chapters": "6-11"},
    # ... más parashiot
]
```

### 3. Script ETL para Torá

```python
# scripts/prepare_tora.py

def parse_tora_text(input_file):
    """
    Parsea texto de la Torá en formato estándar.
    """
    tora_data = {}
    
    # Ejemplo de formato esperado:
    # Génesis 1:1
    # En el principio creó Dios...
    
    current_book = None
    current_chapter = None
    
    for line in input_file:
        if is_book_header(line):
            current_book = extract_book(line)
        elif is_chapter_header(line):
            current_chapter = extract_chapter(line)
        elif is_verse(line):
            verse_num, text = extract_verse(line)
            osis_id = f"{current_book}.{current_chapter}.{verse_num}"
            tora_data[osis_id] = {
                "book": get_spanish_name(current_book),
                "chapter": current_chapter,
                "verse": verse_num,
                "text": text,
                "hebrew": get_hebrew_text(osis_id)  # Opcional
            }
    
    return tora_data
```

### 4. Servicio de Torá

```python
# backend/app/services/tora_service.py

class ToraService:
    def __init__(self):
        self.tora_data = {}
        self.load_tora()
    
    def load_tora(self):
        tora_file = DATA_DIR / "tora_spanish.json"
        if tora_file.exists():
            with open(tora_file) as f:
                self.tora_data = json.load(f)
    
    def get_verse(self, osis_id: str) -> dict:
        return self.tora_data.get(osis_id)
    
    def search_in_tora(self, query: str) -> list:
        results = []
        for osis_id, verse in self.tora_data.items():
            if query.lower() in verse["text"].lower():
                results.append(verse)
        return results
```

## 📜 Añadir el Corán

### 1. Obtener el Texto

Fuentes del Corán en español:
- **Tanzil**: https://tanzil.net/
- **Quran.com**: https://quran.com/
- **Noor International**: Traducciones verificadas

### 2. Canon del Corán

```python
# backend/app/utils/canon_coran.py

CORAN_SURAS = [
    {"num": 1, "arabic": "الفاتحة", "es": "Al-Fatiha (La Apertura)", "ayat": 7},
    {"num": 2, "arabic": "البقرة", "es": "Al-Baqara (La Vaca)", "ayat": 286},
    {"num": 3, "arabic": "آل عمران", "es": "Ali 'Imran (La Familia de Imran)", "ayat": 200},
    # ... 114 suras en total
]

def get_sura_name(num: int) -> str:
    for sura in CORAN_SURAS:
        if sura["num"] == num:
            return sura["es"]
    return f"Sura {num}"
```

### 3. Formato JSON del Corán

```json
{
  "1.1": {
    "sura": 1,
    "sura_name": "Al-Fatiha",
    "ayah": 1,
    "text": "En el nombre de Allah, el Compasivo, el Misericordioso.",
    "arabic": "بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ"
  },
  "1.2": {
    "sura": 1,
    "sura_name": "Al-Fatiha",
    "ayah": 2,
    "text": "Las alabanzas a Allah, Señor de los mundos.",
    "arabic": "الْحَمْدُ لِلَّهِ رَبِّ الْعَالَمِينَ"
  }
}
```

## 📚 Añadir el Talmud

### 1. Estructura del Talmud

El Talmud tiene estructura única:

```
Talmud
├── Mishná (6 órdenes)
│   ├── Zeraim (Semillas)
│   ├── Moed (Festividades)
│   ├── Nashim (Mujeres)
│   ├── Nezikin (Daños)
│   ├── Kodashim (Cosas sagradas)
│   └── Tohorot (Purezas)
└── Guemará (Comentarios)
```

### 2. Formato JSON

```json
{
  "Berajot.1a": {
    "tratado": "Berajot",
    "daf": "1a",
    "mishna": "¿Desde cuándo se recita el Shemá por la noche?",
    "guemara": "Comentario rabínico extenso...",
    "text_es": "Texto en español"
  }
}
```

## 🔄 API Unificada

### Endpoints Genéricos

```python
# backend/app/routes/scripture.py

@router.get("/{scripture}/verse/{reference}")
async def get_verse_any_scripture(
    scripture: str,  # biblia, tora, coran, talmud
    reference: str   # Gen.1.1, 1.1, Berajot.1a
):
    if scripture == "biblia":
        return biblia_service.get_verse(reference)
    elif scripture == "tora":
        return tora_service.get_verse(reference)
    elif scripture == "coran":
        return coran_service.get_ayah(reference)
    elif scripture == "talmud":
        return talmud_service.get_mishna(reference)
    else:
        raise HTTPException(404, "Escritura no encontrada")

@router.post("/{scripture}/sermon")
async def generate_sermon_any_scripture(
    scripture: str,
    topic: str
):
    # Buscar versículos en la escritura seleccionada
    verses = get_service(scripture).search(topic)
    
    # Generar prédica con IA
    return await free_ia_service.generate_sermon_from_verses(
        topic=topic,
        verses=verses,
        scripture_name=get_scripture_name(scripture)
    )
```

## 🎨 Frontend Multi-Escritura

### Selector de Escritura

```tsx
// frontend/src/components/ScriptureSelector.tsx

export default function ScriptureSelector() {
  const [scripture, setScripture] = useState('biblia');
  
  return (
    <select value={scripture} onChange={e => setScripture(e.target.value)}>
      <option value="biblia">📖 Biblia (RVR1909)</option>
      <option value="tora">✡️ Torá</option>
      <option value="coran">☪️ Corán</option>
      <option value="talmud">📚 Talmud</option>
    </select>
  );
}
```

### Búsqueda Multi-Escritura

```tsx
// frontend/src/pages/UniversalSearch.tsx

const searchInScripture = async () => {
  const response = await fetch(
    `http://localhost:8000/${scripture}/search?q=${query}`
  );
  const results = await response.json();
  setResults(results);
};
```

## 📊 Formato Estándar Unificado

Para que todas las escrituras funcionen con el mismo código:

```json
{
  "reference": "Gen.1.1",
  "scripture": "biblia",
  "division": "Génesis",
  "section": 1,
  "verse": 1,
  "text": "En el principio...",
  "original": "בְּרֵאשִׁית...",
  "notes": "Comentario opcional"
}
```

## 🔍 Búsqueda Multi-Escritura

```python
class UniversalScriptureService:
    def search_all(self, query: str) -> dict:
        results = {
            "biblia": biblia_service.search(query),
            "tora": tora_service.search(query),
            "coran": coran_service.search(query),
            "talmud": talmud_service.search(query)
        }
        return results
```

## 🎓 Consideraciones

### Respetar las Tradiciones

1. **Biblia**: Citar traducciones apropiadas
2. **Torá**: Incluir nombres hebreos cuando sea relevante
3. **Corán**: Respetar la transliteración árabe
4. **Talmud**: Citar tractado y daf correctamente

### Licencias

- **Torá**: Muchas traducciones son dominio público
- **Corán**: Verificar licencia de cada traducción
- **Talmud**: Sefaria tiene licencias CC-BY-SA
- **Siempre verificar derechos antes de usar**

### Idiomas

- Texto principal en español
- Original en idioma sagrado (hebreo/árabe) opcional
- Transliteración cuando sea útil

## 🚀 Implementación Paso a Paso

### 1. Añadir Torá (Ejemplo Completo)

```bash
# 1. Descargar texto de la Torá
wget https://www.sefaria.org/download/torah_spanish.json

# 2. Crear script ETL
cd scripts
python prepare_tora.py

# 3. Actualizar backend
cd ../backend/app
# Añadir tora_service.py
# Añadir canon_tora.py

# 4. Actualizar rutas
# Modificar routes/ para incluir endpoints de Torá

# 5. Actualizar frontend
cd ../../frontend/src
# Añadir selector de escritura
# Actualizar búsqueda para soportar Torá
```

## 📚 Recursos

- **Sefaria API**: https://www.sefaria.org/developers
- **Tanzil API**: https://tanzil.net/docs/api
- **Bible API**: https://scripture.api.bible/
- **Quran.com API**: https://quran.api-docs.io/

## 🎉 Resultado Final

Con este sistema puedes:

- ✅ Buscar en múltiples escrituras simultáneamente
- ✅ Generar prédicas/enseñanzas de cualquier tradición
- ✅ Comparar textos entre escrituras
- ✅ Estudios interreligiosos
- ✅ Mismo sistema de IA para todas

---

**El sistema está preparado para ser multi-escritura desde el diseño inicial.**

¿Necesitas ayuda implementando una escritura específica? Abre un issue.

