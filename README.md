# FastAPI - Titanic

## Descripción

Esta práctica consiste en el desarrollo de una API REST con FastAPI para consultar, crear y eliminar pasajeros del Titanic. También incluye un cliente Python para descargar, analizar y visualizar los datos.

## Tecnologías utilizadas

- Python
- FastAPI
- Pydantic
- Requests
- Pandas
- Matplotlib
- uv

## Instalación y ejecución

1. Instalar las dependencias del proyecto:

   `uv sync`

2. Iniciar el servidor:

   `uv run fastapi dev`

3. Acceder a la documentación Swagger:

   http://127.0.0.1:8000/docs

4. Ejecutar el cliente desde una segunda terminal:

   `uv run client.py`

## Endpoints de la API

| Método | Ruta | Descripción |
|---|---|---|
| GET | / | Información general de la API |
| GET | /elements | Listar pasajeros con filtros y paginación |
| GET | /elements/{id} | Consultar un pasajero |
| POST | /elements | Crear un pasajero |
| DELETE | /elements/{id} | Eliminar un pasajero |

## Visualización de datos

El cliente genera dos gráficos con Matplotlib y los guarda en el archivo `graficos.png`:

- Supervivencia según el sexo.
- Distribución de edades.

## Observaciones

Las modificaciones de los pasajeros se almacenan en memoria y no alteran el archivo CSV original.

## Autor

David Gutiérrez Navío
