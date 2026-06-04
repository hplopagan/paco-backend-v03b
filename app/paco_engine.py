from app.config import settings
from app.models import ChatRequest, PacoResponse, AvatarPayload
from app.emergency_rules import detect_emergency_intent
from app.openai_client import ask_openai


def build_emergency_response(intent: str) -> str:
    if intent == "emergency_fall":
        return (
            "Tranquilo. He detectado que puedes haberte caído. "
            "Voy a activar el protocolo de ayuda. No intentes levantarte si te duele algo."
        )
    if intent == "emergency_fire":
        return (
            "He detectado una posible emergencia por fuego o humo. "
            "Voy a activar el protocolo de ayuda. Si puedes salir sin riesgo, sal despacio."
        )
    if intent == "emergency_intrusion":
        return (
            "He detectado una posible intrusión. "
            "Voy a activar el protocolo de ayuda. Mantén la calma y busca un lugar seguro si puedes."
        )
    return "Estoy activando el protocolo de ayuda. Mantén la calma."


async def process_user_message(request: ChatRequest) -> PacoResponse:
    emergency_intent = detect_emergency_intent(request.message)

    if emergency_intent:
        return PacoResponse(
            priority=1,
            intent=emergency_intent,
            text=build_emergency_response(emergency_intent),
            source="FASTAPI_LOCAL_RULES",
            action={
                "type": "emergency_protocol",
                "target": "configured_contacts",
                "simulated": True,
            },
            avatar=AvatarPayload(speak=True, provider="mock"),
        )

    if settings.PACO_USE_OPENAI:
        try:
            answer = ask_openai(request.message)
            return PacoResponse(
                priority=3,
                intent="conversation",
                text=answer,
                source="OPENAI",
                action=None,
                avatar=AvatarPayload(speak=True, provider="mock"),
            )
        except Exception as exc:
            return PacoResponse(
                priority=3,
                intent="conversation_fallback",
                text=(
                    "No he podido conectar con OpenAI. "
                    "Respondo en modo local de respaldo. "
                    f"Detalle técnico: {str(exc)}"
                ),
                source="FASTAPI_FALLBACK",
                action=None,
                avatar=AvatarPayload(speak=True, provider="mock"),
            )

    return PacoResponse(
        priority=3,
        intent="conversation_mock",
        text="Estoy funcionando desde el backend Paco, pero OpenAI aún no está activado.",
        source="FASTAPI_MOCK",
        action=None,
        avatar=AvatarPayload(speak=True, provider="mock"),
    )
