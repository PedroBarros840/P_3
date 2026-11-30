# ---------- Etapa 1: compilar la aplicación Vue ----------
FROM node:22-alpine AS build

# Carpeta de trabajo dentro del contenedor
WORKDIR /app

# Primero copiamos solo las dependencias y las instalamos (así se aprovecha la caché)
COPY package.json package-lock.json ./
RUN npm ci

# Después copiamos el resto del código y compilamos (genera la carpeta dist)
COPY . .
RUN npm run build

# ---------- Etapa 2: servir los ficheros con nginx ----------
FROM nginx:alpine

# Copiamos la configuración de nginx
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Copiamos solo el resultado de la etapa 1
COPY --from=build /app/dist /usr/share/nginx/html

# Puerto en el que escucha nginx
EXPOSE 80
