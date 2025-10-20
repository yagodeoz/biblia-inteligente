"""
Servicio de IA que soporta OpenAI y Ollama.
"""
import os
import json
from typing import Optional
import httpx
from dotenv import load_dotenv

load_dotenv()


class IAService:
    def __init__(self):
        self.openai_key = os.getenv("OPENAI_API_KEY")
        self.use_ollama = os.getenv("USE_OLLAMA", "false").lower() == "true"
        self.ollama_url = os.getenv("OLLAMA_URL", "http://localhost:11434")
        self.model = os.getenv("OLLAMA_MODEL", "llama2")

    async def _call_openai(self, prompt: str, system_prompt: str = "") -> str:
        """Llama a la API de OpenAI."""
        if not self.openai_key:
            return "Error: OPENAI_API_KEY no configurada."

        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        try:
            async with httpx.AsyncClient(timeout=60.0) as client:
                response = await client.post(
                    "https://api.openai.com/v1/chat/completions",
                    headers={
                        "Authorization": f"Bearer {self.openai_key}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "model": "gpt-4o-mini",
                        "messages": messages,
                        "temperature": 0.7,
                        "max_tokens": 2000
                    }
                )
                response.raise_for_status()
                data = response.json()
                return data["choices"][0]["message"]["content"]
        except Exception as e:
            return f"Error llamando a OpenAI: {str(e)}"

    async def _call_ollama(self, prompt: str, system_prompt: str = "") -> str:
        """Llama a Ollama local."""
        try:
            full_prompt = f"{system_prompt}\n\n{prompt}" if system_prompt else prompt
            
            async with httpx.AsyncClient(timeout=60.0) as client:
                response = await client.post(
                    f"{self.ollama_url}/api/generate",
                    json={
                        "model": self.model,
                        "prompt": full_prompt,
                        "stream": False
                    }
                )
                response.raise_for_status()
                data = response.json()
                return data.get("response", "")
        except httpx.ConnectError:
            return "Error: No se pudo conectar a Ollama. Asegúrate de que esté ejecutándose en localhost:11434"
        except Exception as e:
            return f"Error llamando a Ollama: {str(e)}"

    async def generate_completion(self, prompt: str, system_prompt: str = "") -> str:
        """
        Genera una respuesta usando el modelo configurado (OpenAI u Ollama).
        """
        if self.use_ollama:
            return await self._call_ollama(prompt, system_prompt)
        else:
            return await self._call_openai(prompt, system_prompt)

    async def generate_sermon(self, topic: str, verses: list[dict]) -> dict:
        """
        Genera una prédica basada en un tema y versículos.
        """
        verses_text = "\n".join([
            f"- {v.get('book', '')} {v.get('chapter', '')}:{v.get('verse', '')} - {v.get('text', '')}"
            for v in verses
        ])

        system_prompt = """Eres un pastor evangélico experimentado que prepara prédicas bíblicas 
edificantes, doctrinalmente sólidas y aplicables a la vida contemporánea. 
Usa un tono pastoral, cálido y accesible."""

        prompt = f"""Genera una prédica en español sobre el tema "{topic}" usando estos versículos:

{verses_text}

La prédica debe incluir:
1. Un título atractivo
2. Una introducción breve (2-3 párrafos)
3. 3 puntos principales bien desarrollados, cada uno con:
   - Un subtítulo claro
   - Desarrollo del punto (2-3 párrafos)
   - Referencias a los versículos proporcionados
4. Una aplicación práctica para la vida diaria
5. Una oración final

IMPORTANTE: Solo usa los versículos proporcionados. No inventes referencias bíblicas.

Formato de respuesta (JSON):
{{
    "title": "título de la prédica",
    "introduction": "texto de introducción",
    "points": [
        {{
            "title": "Punto 1",
            "content": "desarrollo del punto",
            "verses": ["Gen.1.1", "John.3.16"]
        }}
    ],
    "application": "aplicación práctica",
    "closing_prayer": "oración final"
}}
"""

        response = await self.generate_completion(prompt, system_prompt)
        
        # Intenta parsear como JSON
        try:
            # Extrae JSON si está envuelto en markdown
            json_marker = "```json"
            if json_marker in response:
                response = response.split(json_marker)[1].split("```")[0].strip()
            elif "```" in response:
                response = response.split("```")[1].split("```")[0].strip()
            
            return json.loads(response)
        except (json.JSONDecodeError, IndexError, KeyError):
            # Si falla el parsing, retorna estructura básica
            return {
                "title": f"Prédica sobre {topic}",
                "introduction": response[:500] if response else "No se pudo generar la prédica.",
                "points": [
                    {
                        "title": "Contenido generado",
                        "content": response[500:] if len(response) > 500 else "",
                        "verses": []
                    }
                ],
                "application": "Aplica estos principios en tu vida diaria.",
                "closing_prayer": "Señor, ayúdanos a vivir según tu Palabra. Amén."
            }

    async def explain_mystery(self, theme: str) -> dict:
        """
        Explica un misterio o tema profundo de la Biblia.
        """
        system_prompt = """Eres un teólogo bíblico que explica misterios y temas profundos 
de la Escritura con claridad, citando pasajes canónicos y presentando diferentes 
interpretaciones cuando sea apropiado."""

        prompt = f"""Explica el misterio o tema bíblico: "{theme}"

Incluye:
1. Una explicación clara del tema (3-4 párrafos)
2. Pasajes bíblicos relevantes (referencias OSIS como Gen.1.1, John.3.16)
3. Diferentes interpretaciones o perspectivas teológicas cuando aplique
4. Aplicación espiritual del tema

Sé académico pero accesible. Cita solo referencias bíblicas reales.

Formato de respuesta (JSON):
{{
    "theme": "{theme}",
    "explanation": "explicación detallada",
    "passages": ["Gen.1.1", "Rev.1.1"],
    "interpretations": "diferentes perspectivas"
}}
"""

        response = await self.generate_completion(prompt, system_prompt)
        
        try:
            json_marker = "```json"
            if json_marker in response:
                response = response.split(json_marker)[1].split("```")[0].strip()
            elif "```" in response:
                response = response.split("```")[1].split("```")[0].strip()
            
            return json.loads(response)
        except (json.JSONDecodeError, IndexError, KeyError):
            return {
                "theme": theme,
                "explanation": response,
                "passages": [],
                "interpretations": ""
            }

    async def prophecy_mapping(self, topic: str) -> dict:
        """
        Mapea un tema con profecías bíblicas (sin fechas, solo temático).
        """
        system_prompt = """Eres un estudioso de la profecía bíblica que presenta 
interpretaciones temáticas sin especular sobre fechas o eventos futuros específicos. 
Siempre incluyes un disclaimer sobre la diversidad de interpretaciones."""

        prompt = f"""Relaciona el tema "{topic}" con pasajes proféticos de la Biblia.

IMPORTANTE:
- NO establezcas fechas ni afirmes cumplimientos específicos
- Presenta diferentes posturas interpretativas (preterista, historicista, futurista)
- Usa solo referencias bíblicas reales
- Mantén un tono informativo, no dogmático

Incluye:
1. Explicación del tema profético (3-4 párrafos)
2. Pasajes proféticos relevantes
3. Diferentes interpretaciones teológicas
4. Un disclaimer sobre la naturaleza interpretativa

Formato de respuesta (JSON):
{{
    "topic": "{topic}",
    "explanation": "explicación del tema profético",
    "passages": ["Isa.53.1", "Dan.7.1"],
    "interpretations": ["interpretación 1", "interpretación 2"],
    "disclaimer": "disclaimer sobre interpretaciones"
}}
"""

        response = await self.generate_completion(prompt, system_prompt)
        
        try:
            json_marker = "```json"
            if json_marker in response:
                response = response.split(json_marker)[1].split("```")[0].strip()
            elif "```" in response:
                response = response.split("```")[1].split("```")[0].strip()
            
            data = json.loads(response)
            # Asegura que siempre haya disclaimer
            if "disclaimer" not in data or not data["disclaimer"]:
                data["disclaimer"] = "Las interpretaciones proféticas varían entre tradiciones cristianas. Este contenido es informativo y no dogmático."
            return data
        except (json.JSONDecodeError, IndexError, KeyError):
            return {
                "topic": topic,
                "explanation": response,
                "passages": [],
                "interpretations": [],
                "disclaimer": "Las interpretaciones proféticas varían entre tradiciones cristianas. Este contenido es informativo y no dogmático."
            }


# Instancia global del servicio
ia_service = IAService()

