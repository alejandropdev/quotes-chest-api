# 🗃️ Quotes Chest API

API REST construida con **FastAPI** y **PostgreSQL** para guardar frases de libros. Permite crear, consultar, actualizar y eliminar usuarios, libros y frases, con autenticación por API key y endpoints de analíticas.

---

## ⚙️ Requisitos previos

- [Python 3.10+](https://www.python.org/downloads/)
- [PostgreSQL](https://www.postgresql.org/download/)
- [DBeaver](https://dbeaver.io/download/)

---

## 🚀 Pasos para correr el proyecto

### 1. Descargar el archivo SQL

Descarga el script de la base de datos desde:
👉 https://www.alejandroparrado.com/blog/quotes-chest-sql

---

### 2. Instalar PostgreSQL y DBeaver

Instala ambas herramientas usando los links de arriba. Durante la instalación de PostgreSQL anota bien el **puerto** (por defecto `5432`) y la **contraseña** que le asignes al usuario `postgres`.

---

### 3. Conectar DBeaver a PostgreSQL

Abre DBeaver y crea una nueva conexión:

1. Click en **Nueva conexión** (ícono de enchufe)
2. Selecciona **PostgreSQL**
3. Ingresa `localhost`, puerto `5432`, usuario `postgres` y la contraseña que definiste
4. Click en **Finalizar**

---

### 4. Crear la base de datos

En DBeaver, dentro de la conexión de PostgreSQL:

1. Click derecho sobre **Databases**
2. Selecciona **Create Database**
3. Nómbrala `quotes_chest`
4. Click en **OK**

---

### 5. Conectarse a la base de datos

1. Click derecho sobre la conexión de PostgreSQL
2. Selecciona **Edit Connection**
3. En el campo **Database** escribe `quotes_chest`
4. Click en **Finalizar**

---

### 6. Ejecutar el script SQL

1. En DBeaver, click derecho sobre la base de datos `quotes_chest`
2. Selecciona **SQL Editor → New SQL Script**
3. Pega o abre el archivo `.sql` descargado en el paso 1
4. Ejecuta todo con **Ctrl + Alt + Enter**

Esto creará las tablas e insertará los datos de ejemplo.

---

### 7. Crear y activar el entorno virtual

```bash
python -m venv venv

# Mac/Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

---

### 8. Instalar dependencias

Instala las dependencias del proyecto con:

```bash
pip install -r requirements.txt
```

---

### 9. Configurar variables de entorno

Crea un archivo `.env` en la raíz del proyecto con el siguiente contenido:

```
DATABASE_URL=postgresql://postgres:TU_CONTRASEÑA@localhost:5432/quotes_chest
API_KEY=una_clave_secreta_cualquiera
```

Reemplaza `TU_CONTRASEÑA` con la contraseña que le asignaste a PostgreSQL.

---

### 10. Correr el servidor (local)

```bash
uvicorn main:app --reload
```

Cuando veas esto en la terminal, el servidor está listo:

```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

Abre el link con **Ctrl + Click** directamente desde la terminal.

---

### 11. Hacer requests desde Swagger

Navega a:

```
http://127.0.0.1:8000/docs
```

Ahí encontrarás la documentación interactiva. Para hacer una petición:

1. Click en el endpoint que quieras probar
2. Click en **Try it out**
3. Agrega tu API key en el campo `x-api-key`
4. Completa los campos necesarios y click en **Execute**

---

## 🐳 Correr el proyecto con Docker

Con Docker no necesitas instalar Python ni PostgreSQL en tu máquina: todo corre en contenedores.

### 1. Requisitos

- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/)

### 2. Configurar variables de entorno

En la raíz del proyecto:

```bash
cp .env.example .env
```

Edita el archivo `.env` si quieres cambiar:

- `API_KEY`: la clave que usarás en el header `x-api-key`
- Credenciales de PostgreSQL (`POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB`)
- `DATABASE_URL` si quieres una configuración diferente

Los valores por defecto son:

```bash
POSTGRES_USER=quotes
POSTGRES_PASSWORD=quotes
POSTGRES_DB=quotes_chest
DATABASE_URL=postgresql+psycopg2://quotes:quotes@db:5432/quotes_chest
```

### 3. Levantar la base de datos y la API

Desde la raíz del proyecto:

```bash
docker compose up --build
```

Esto hará:

- Construir la imagen de la API (instalando dependencias de `requirements.txt`)
- Levantar un contenedor de PostgreSQL
- Crear la base de datos `quotes_chest` y ejecutar `quotes_chest.sql` automáticamente (tablas + datos de ejemplo)
- Iniciar el servidor Uvicorn con la API en el puerto `8000`

### 4. Probar la API en Docker

Cuando todo esté arriba, abre:

```bash
http://localhost:8000/docs
```

Usa la API key que hayas configurado en tu `.env` en el header `x-api-key`.

### 5. Reiniciar la base de datos (opcional)

Si quieres borrar la base de datos y volver a crearla desde `quotes_chest.sql`:

```bash
docker compose down -v
docker compose up --build
```

El volumen `db_data` se recreará y PostgreSQL volverá a ejecutar el script `quotes_chest.sql`.