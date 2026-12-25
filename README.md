# Linkoteca

Biblioteca personal de enlaces: adaptación en español de [Linkding](https://github.com/sissbruecker/linkding), un servicio de marcadores autoalojado que utiliza SQLite.

Linkoteca permite guardar, organizar, buscar y compartir tus enlaces desde un navegador, con etiquetas, paquetes, archivo, modo lector y acceso mediante API o feeds RSS. Toda la interfaz está traducida al español.

## Requisitos

- Docker con Docker Compose (incluido en Docker Desktop).

## Instalación

1. Clona este repositorio y entra en la carpeta del proyecto:

   ```bash
   git clone https://github.com/elprofeJLuis/Linkoteca.git
   cd Linkoteca
   ```

2. Copia el archivo de variables de entorno de ejemplo a `.env` y edítalo con tus valores (usuario administrador, contraseña segura y tu dominio):

   ```bash
   cp .env.example .env
   ```

   En Windows (PowerShell):

   ```powershell
   Copy-Item .env.example .env
   ```

3. Copia el archivo de Docker Compose de ejemplo a `docker-compose.yml`:

   ```bash
   cp docker-compose.example.yml docker-compose.yml
   ```

   En Windows (PowerShell):

   ```powershell
   Copy-Item docker-compose.example.yml docker-compose.yml
   ```

4. Levanta el servicio:

   ```bash
   docker compose up -d --build
   ```

5. Abre `http://localhost:9090` en tu navegador e inicia sesión con el usuario y la contraseña definidos en `.env`.

## Datos y seguridad

- Los datos (incluida la base de datos SQLite) se guardan en la carpeta `./data/`, que está excluida del repositorio.
- El archivo `.env` y el `docker-compose.yml` local también están excluidos de Git mediante `.gitignore`, para no subir contraseñas ni datos personales.
- Actualiza el contenedor con `docker compose pull` (si procede) o reconstruyendo con `docker compose up -d --build`.

## Licencia

Linkoteca es una adaptación de Linkding. Consulta el archivo de licencia del proyecto original dentro de la carpeta `src/` si se incluye.
