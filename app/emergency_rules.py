from typing import Optional

EMERGENCY_PATTERNS = {
    "emergency_fall": [
        "me he caído",
        "me he caido",
        "me caí",
        "me cai",
        "estoy en el suelo",
        "no puedo levantarme",
        "ayuda me he caído",
    ],
    "emergency_fire": [
        "fuego",
        "hay fuego",
        "humo",
        "incendio",
        "se está quemando",
        "se esta quemando",
    ],
    "emergency_intrusion": [
        "me están robando",
        "me estan robando",
        "han entrado en casa",
        "hay un ladrón",
        "hay un ladron",
        "socorro",
    ],
}


def detect_emergency_intent(message: str) -> Optional[str]:
    text = message.lower().strip()
    for intent, patterns in EMERGENCY_PATTERNS.items():
        for pattern in patterns:
            if pattern in text:
                return intent
    return None
