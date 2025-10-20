"""
Servicio de IA GRATUITO usando modelos locales (Ollama, transformers, etc.)
Sin costos de API - Todo local y gratis
"""
import os
import json
from typing import Optional, List, Dict
import httpx
from dotenv import load_dotenv

load_dotenv()


class FreeIAService:
    """
    Servicio de IA completamente gratuito.
    Soporta múltiples modelos locales sin costo.
    """
    
    def __init__(self):
        # Configuración de Ollama (gratis, local)
        self.ollama_url = os.getenv("OLLAMA_URL", "http://localhost:11434")
        self.ollama_model = os.getenv("OLLAMA_MODEL", "llama3.2")
        
        # Configuración alternativa: LM Studio (también gratis)
        self.lmstudio_url = os.getenv("LMSTUDIO_URL", "http://localhost:1234")
        
        # Seleccionar backend
        self.backend = os.getenv("FREE_IA_BACKEND", "ollama")  # ollama, lmstudio, local
        
    async def _call_ollama(self, prompt: str, system_prompt: str = "", temperature: float = 0.7) -> str:
        """
        Llama a Ollama local (100% gratis).
        Instalar: https://ollama.ai/
        Modelos: llama3.2, mistral, phi, gemma, etc.
        """
        try:
            full_prompt = f"{system_prompt}\n\n{prompt}" if system_prompt else prompt
            
            async with httpx.AsyncClient(timeout=120.0) as client:
                response = await client.post(
                    f"{self.ollama_url}/api/generate",
                    json={
                        "model": self.ollama_model,
                        "prompt": full_prompt,
                        "stream": False,
                        "options": {
                            "temperature": temperature,
                            "num_predict": 2000,
                        }
                    }
                )
                
                if response.status_code == 200:
                    data = response.json()
                    return data.get("response", "")
                else:
                    return f"Error {response.status_code}: {response.text}"
                    
        except httpx.ConnectError:
            return """Error: No se pudo conectar a Ollama.

Solución:
1. Instala Ollama: https://ollama.ai/
2. Ejecuta: ollama run llama3.2
3. Deja Ollama corriendo en background
4. Reinicia el backend

Ollama es 100% GRATIS y local."""
        except Exception as e:
            return f"Error llamando a Ollama: {str(e)}"

    async def _call_lmstudio(self, prompt: str, system_prompt: str = "") -> str:
        """
        Llama a LM Studio local (100% gratis).
        Descarga: https://lmstudio.ai/
        """
        try:
            messages = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            messages.append({"role": "user", "content": prompt})
            
            async with httpx.AsyncClient(timeout=120.0) as client:
                response = await client.post(
                    f"{self.lmstudio_url}/v1/chat/completions",
                    json={
                        "messages": messages,
                        "temperature": 0.7,
                        "max_tokens": 2000
                    }
                )
                
                if response.status_code == 200:
                    data = response.json()
                    return data["choices"][0]["message"]["content"]
                else:
                    return f"Error {response.status_code}"
                    
        except Exception as e:
            return f"Error llamando a LM Studio: {str(e)}"

    async def generate_completion(self, prompt: str, system_prompt: str = "") -> str:
        """
        Genera respuesta usando el backend configurado (TODO GRATIS).
        """
        if self.backend == "lmstudio":
            return await self._call_lmstudio(prompt, system_prompt)
        else:  # ollama por defecto
            return await self._call_ollama(prompt, system_prompt)

    async def generate_sermon_from_verses(
        self, 
        topic: str, 
        verses: List[Dict],
        scripture_name: str = "Biblia RVR1909"
    ) -> dict:
        """
        Genera una prédica usando SOLO los versículos reales de la base de datos.
        100% gratis, sin APIs pagas.
        
        Args:
            topic: Tema de la prédica (ej: "amor", "fe", "perdón")
            verses: Lista de versículos de la BD con {book, chapter, verse, text}
            scripture_name: Nombre de la escritura (Biblia, Torá, Corán, etc.)
        """
        
        # Construir lista de versículos con referencias
        verses_text = "\n\n".join([
            f"📖 {v.get('book', '')} {v.get('chapter', '')}:{v.get('verse', '')}\n"
            f'"{v.get("text", "")}"'
            for v in verses[:10]  # Limitar a 10 versículos para no saturar el prompt
        ])

        system_prompt = f"""Eres un pastor evangélico experimentado que prepara prédicas bíblicas 
edificantes y aplicables a la vida contemporánea. Trabajas con {scripture_name}.

REGLAS IMPORTANTES:
1. USA SOLO los versículos proporcionados
2. NO inventes referencias bíblicas
3. Cita los versículos exactamente como se te dan
4. Tono: pastoral, cálido, accesible
5. Enfoque: práctico y aplicable"""

        prompt = f"""Genera una prédica completa en español sobre el tema: "{topic}"

VERSÍCULOS DISPONIBLES (usa SOLO estos):
{verses_text}

ESTRUCTURA REQUERIDA:

1. TÍTULO: Un título atractivo y memorable para la prédica

2. INTRODUCCIÓN (2-3 párrafos):
   - Conecta el tema con la vida diaria
   - Genera interés en el tema
   - Presenta la relevancia del tema

3. TRES PUNTOS PRINCIPALES:
   
   PUNTO 1: [Título del punto]
   - Desarrollo (2-3 párrafos)
   - Cita los versículos relevantes con su referencia exacta
   - Explica su significado
   
   PUNTO 2: [Título del punto]
   - Desarrollo (2-3 párrafos)
   - Cita los versículos relevantes con su referencia exacta
   - Explica su significado
   
   PUNTO 3: [Título del punto]
   - Desarrollo (2-3 párrafos)
   - Cita los versículos relevantes con su referencia exacta
   - Explica su significado

4. APLICACIÓN PRÁCTICA (2-3 párrafos):
   - ¿Cómo aplicar esto hoy?
   - Ejemplos concretos
   - Pasos prácticos

5. ORACIÓN FINAL (1 párrafo):
   - Oración pastoral para cerrar
   - Tono personal y conmovedor

IMPORTANTE: Mantén un tono pastoral, cálido y edificante. No seas dogmático.
"""

        response = await self.generate_completion(prompt, system_prompt)
        
        # Parsear la respuesta en estructura
        # Si la IA devuelve JSON, genial. Si no, parseamos texto plano
        return self._parse_sermon_response(response, topic, verses)

    def _parse_sermon_response(self, response: str, topic: str, verses: List[Dict]) -> dict:
        """
        Parsea la respuesta de la IA en una estructura de prédica.
        Maneja tanto JSON como texto plano.
        """
        try:
            # Intentar parsear como JSON primero
            if "{" in response and "}" in response:
                # Extraer JSON si está envuelto en markdown
                json_start = response.find("{")
                json_end = response.rfind("}") + 1
                json_str = response[json_start:json_end]
                return json.loads(json_str)
        except:
            pass
        
        # Si no es JSON, parsear como texto plano
        # Esta es una implementación simple, mejórable
        lines = response.split("\n")
        
        # Buscar el título (primera línea no vacía o que contenga "TÍTULO")
        title = f"Prédica sobre {topic}"
        for line in lines[:10]:
            line = line.strip()
            if line and len(line) > 10 and not line.startswith("#"):
                title = line.replace("TÍTULO:", "").replace("Título:", "").strip()
                break
        
        # Retornar estructura básica
        # La IA habrá generado buen contenido en texto plano
        return {
            "title": title,
            "topic": topic,
            "introduction": self._extract_section(response, ["INTRODUCCIÓN", "Introducción"]),
            "points": [
                {
                    "title": f"Punto {i+1}",
                    "content": self._extract_section(response, [f"PUNTO {i+1}", f"Punto {i+1}"]),
                    "verses": [f"{v['book']} {v['chapter']}:{v['verse']}" for v in verses[i:i+3]]
                }
                for i in range(3)
            ],
            "application": self._extract_section(response, ["APLICACIÓN", "Aplicación"]),
            "closing_prayer": self._extract_section(response, ["ORACIÓN", "Oración"])
        }

    def _extract_section(self, text: str, markers: List[str]) -> str:
        """
        Extrae una sección del texto basándose en marcadores.
        """
        text_lower = text.lower()
        for marker in markers:
            marker_lower = marker.lower()
            if marker_lower in text_lower:
                start = text_lower.find(marker_lower)
                # Buscar el siguiente marcador o final
                end = len(text)
                next_markers = ["punto", "aplicación", "oración", "conclusión"]
                for next_mark in next_markers:
                    pos = text_lower.find(next_mark, start + len(marker_lower))
                    if pos > start and pos < end:
                        end = pos
                
                section = text[start:end].strip()
                # Limpiar el marcador del inicio
                for m in markers:
                    section = section.replace(m + ":", "").replace(m, "")
                return section.strip()[:1000]  # Limitar a 1000 caracteres por sección
        
        # Si no encuentra la sección, devolver una parte del texto
        return text[:500] if text else "Contenido generado por IA."

    async def explain_mystery(
        self, 
        theme: str,
        related_verses: List[Dict] = None,
        scripture_name: str = "Biblia"
    ) -> dict:
        """
        Explica un misterio usando versículos reales de la BD.
        """
        verses_context = ""
        if related_verses:
            verses_context = "\n\nVERSÍCULOS RELACIONADOS:\n" + "\n".join([
                f"• {v['book']} {v['chapter']}:{v['verse']} - {v['text'][:100]}"
                for v in related_verses[:5]
            ])

        system_prompt = f"""Eres un teólogo bíblico que explica misterios de {scripture_name} 
con claridad, citando pasajes canónicos."""

        prompt = f"""Explica el misterio o tema: "{theme}"

{verses_context}

Incluye:
1. Explicación clara (3-4 párrafos)
2. Contexto histórico y cultural
3. Referencias bíblicas (solo las proporcionadas o muy conocidas)
4. Diferentes interpretaciones cuando aplique
5. Aplicación espiritual

Sé académico pero accesible."""

        response = await self.generate_completion(prompt, system_prompt)
        
        # Extraer referencias mencionadas
        passages = []
        if related_verses:
            passages = [f"{v['book']} {v['chapter']}:{v['verse']}" for v in related_verses]
        
        return {
            "theme": theme,
            "explanation": response,
            "passages": passages,
            "interpretations": "Ver explicación completa arriba"
        }

    async def prophecy_mapping(
        self, 
        topic: str,
        related_verses: List[Dict] = None,
        scripture_name: str = "Biblia"
    ) -> dict:
        """
        Análisis profético temático usando versículos reales.
        """
        verses_context = ""
        if related_verses:
            verses_context = "\n\nPASAJES PROFÉTICOS:\n" + "\n".join([
                f"• {v['book']} {v['chapter']}:{v['verse']} - {v['text'][:100]}"
                for v in related_verses[:5]
            ])

        system_prompt = f"""Eres un estudioso de profecía de {scripture_name} que presenta 
interpretaciones temáticas sin especular sobre fechas. Incluyes múltiples perspectivas."""

        prompt = f"""Analiza el tema profético: "{topic}"

{verses_context}

IMPORTANTE:
- NO establezcas fechas
- NO afirmes cumplimientos específicos
- Presenta diferentes posturas (preterista, historicista, futurista)
- Usa solo referencias reales
- Tono informativo, no dogmático

Incluye:
1. Explicación del tema (3-4 párrafos)
2. Contexto de los pasajes proféticos
3. Diferentes interpretaciones teológicas
4. Relevancia contemporánea

DISCLAIMER OBLIGATORIO AL FINAL."""

        response = await self.generate_completion(prompt, system_prompt)
        
        passages = []
        if related_verses:
            passages = [f"{v['book']} {v['chapter']}:{v['verse']}" for v in related_verses]
        
        return {
            "topic": topic,
            "explanation": response,
            "passages": passages,
            "interpretations": ["Ver análisis completo arriba"],
            "disclaimer": "Las interpretaciones proféticas varían entre tradiciones. Este contenido es informativo y no dogmático."
        }


# Instancia global
free_ia_service = FreeIAService()

