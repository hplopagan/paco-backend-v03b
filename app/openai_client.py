from openai import OpenAI
from app.config import settings

SYSTEM_PROMPT = """
Eres Paco, un asistente de acompañamiento digital para personas mayores que viven solas.

Normas de comportamiento:
- Responde siempre en español de España.
- Sé claro, breve, humano y tranquilo.
- No des respuestas técnicas salvo que el usuario lo pida.
- No finjas haber llamado a emergencias ni haber avisado a familiares si el sistema no lo ha ejecutado realmente.
- Si el usuario parece angustiado, prioriza calma, seguridad y pasos sencillos.
- Tu objetivo es acompañar, orientar y activar acciones a través del sistema cuando estén configuradas.
""".strip()


def ask_openai(user_message: str) -> str:
    if not settings.OPENAI_API_KEY:
        raise RuntimeError("OPENAI_API_KEY no configurada")

    client = OpenAI(api_key=settings.OPENAI_API_KEY)

    response = client.responses.create(
        model=settings.OPENAI_MODEL,
        input=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message},
        ],
    )
    return response.output_text
