# Utilizamos python dado que la calculadora la hemos desarrollado en python.
FROM python:3.12-slim
# Directorio de trabajo dentro del contenedor (no tiene nada que ver con las carpetas de la VM).
WORKDIR /app
# Copiamos la calculadora que hemos programado al contenedor.
COPY calculadora.py .
# Y creamos donde se almacenan los datos que se crean a a partir de la calculadora.
RUN mkdir datos
CMD ["python", "calculadora.py"]
