# Paco Backend V0.3B Cloud

Backend de Paco preparado para desplegar en la nube y conectar la app móvil con OpenAI/ChatGPT sin guardar la clave API dentro de la app.

## Qué incluye

- FastAPI.
- Conexión con OpenAI Responses API.
- Reglas locales de emergencia antes de llamar a OpenAI.
- Endpoints:
  - `GET /health`
  - `GET /openai/status`
  - `POST /paco/chat`
- Preparado para Render, Railway o Google Cloud Run.
- Dockerfile incluido.

## Variables de entorno necesarias

Configurar en el servidor, nunca dentro de la app móvil:

```text
PACO_USE_OPENAI=true
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4.1-mini
PACO_BACKEND_TOKEN=un_token_largo_privado
```

`PACO_BACKEND_TOKEN` es opcional, pero recomendable. Si lo configuras, la app tendrá que mandar la cabecera:

```text
X-Paco-Token: un_token_largo_privado
```

## Prueba local opcional

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Pero el objetivo de esta versión es evitar depender del Mac y desplegar en nube.

## Prueba de chat

POST `/paco/chat`

```json
{
  "user_id": "juan",
  "message": "Hola Paco, dime si estás conectado a ChatGPT.",
  "device_id": "android_test",
  "online": true
}
```

Si OpenAI está bien configurado, la respuesta incluirá:

```json
"source": "OPENAI"
```

Si escribes `me he caído`, debe responder por reglas locales:

```json
"source": "FASTAPI_LOCAL_RULES"
```

Eso es intencionado: emergencia primero, OpenAI después.
