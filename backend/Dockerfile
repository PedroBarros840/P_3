# Imagen base con Python ya instalado
FROM python:3.12-slim

# Carpeta de trabajo dentro del contenedor
WORKDIR /app

# Primero copiamos solo las dependencias y las instalamos (así se aprovecha la caché)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Después copiamos el resto del código
COPY . .

# Puerto en el que escucha la API
EXPOSE 5000

# Arrancamos la API con gunicorn escuchando en todas las interfaces y enseñando las peticiones en los logs.
# Las plataformas cloud (Render, Railway, Fly.io...) nos dicen en qué puerto escuchar con la variable PORT.
# Si no existe (VM / docker compose) usamos el 5000 de siempre. Usamos "sh -c" para que se sustituya la variable.
CMD ["sh", "-c", "gunicorn --bind 0.0.0.0:${PORT:-5000} --access-logfile - app:app"]
