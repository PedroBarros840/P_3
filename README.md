# Práctica 3: despliegue en la nube

Marc Martínez y Pedro Barros

Aplicación de la asignatura (Vue + Flask + PostgreSQL) desplegada públicamente:

| Parte | Plataforma | URL |
|---|---|---|
| Frontend | Cloudflare Pages | `https://TODO.pages.dev` |
| Backend | Render (Docker) | `https://TODO.onrender.com/api/juegos` |
| Base de datos | Neon (PostgreSQL) | — |

> El backend usa el plan gratuito de Render: si nadie lo ha usado en 15 minutos, la primera carga tarda alrededor de un minuto.

## Carpetas

- `backend/`: API de Flask con su Dockerfile (python:3.12-slim + gunicorn).
- `frontend/`: aplicación Vue (Vite). Dockerfile multi-etapa con nginx para la VM.
- `calculadora/`: contenedor de prueba de la práctica 2B.
- `docker-compose.yml`: despliegue en la VM (práctica 2B).
- `render.yaml`: descripción del servicio del backend para Render.

## Variables de entorno

| Variable | Dónde | Para qué |
|---|---|---|
| `DATABASE_URL` | Render | Cadena de conexión de Neon (`postgresql://...?sslmode=require`) |
| `FRONTEND_URL` | Render | URL del frontend, para CORS |
| `VITE_API_URL` | Cloudflare Pages (al compilar) | URL de la API, p. ej. `https://TODO.onrender.com/api` |

Sin estas variables la aplicación funciona como en la práctica 2B (PostgreSQL en la VM y nginx reenviando `/api`).

## Despliegue en la VM (como en la 2B)

```bash
docker compose up -d --build
```

## Tests contra el backend desplegado

```bash
python backend/test_api.py https://TODO.onrender.com/api
```
