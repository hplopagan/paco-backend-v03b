# Despliegue recomendado para Paco V0.3B

## Recomendación actual

Para avanzar rápido, desplegar primero en Render o Railway. Cuando Paco esté más maduro, migrar a Google Cloud Run.

## Por qué no Google Drive

Google Drive sirve para guardar archivos, pero no ejecuta un backend permanente con endpoints como `/paco/chat`. No sustituye a FastAPI.

## Opción 1: Render / Railway

Ventajas:

- Más sencillo para pruebas.
- URL pública automática.
- Variables de entorno desde panel web.
- No hay que arrancar nada en el Mac.

Flujo:

```text
App Paco → Backend Paco en nube → OpenAI
```

## Opción 2: Google Cloud Run

Ventajas:

- Más profesional y escalable.
- Adecuado para versión más seria.
- Despliegue de FastAPI soportado.
- La clave OpenAI queda protegida como variable de entorno o secreto.

Cloud Run puede desplegar aplicaciones FastAPI y construir el contenedor desde código fuente o Dockerfile.

## Qué pondrá la app

La app ya no apuntará a la IP del Mac. Apuntará a algo como:

```text
https://paco-backend.onrender.com
```

o:

```text
https://paco-backend-xxxxx.run.app
```

## Qué no debe hacerse

No meter `OPENAI_API_KEY` dentro de Android.
