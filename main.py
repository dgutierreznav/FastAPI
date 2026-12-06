from fastapi import FastAPI, Query, HTTPException
from pydantic import BaseModel, Field
from typing import Literal
import pandas as pd

app = FastAPI()

# Cargamos los datos
df = pd.read_csv("titanic3.csv")

# Añadimos un identificador a cada pasajero
df.insert(0, "id", range(1, len(df) + 1))

# Sustituimos los valores NaN por None
df = df.astype(object).where(pd.notna(df), None)

# Convertimos el DataFrame en una lista de diccionarios
pasajeros = df.to_dict(orient="records")

siguiente_id = len(pasajeros) + 1

# Modelo de validación de pasajeros
class Pasajero(BaseModel):
    pclass: int = Field(ge=1, le=3)
    survived: int = Field(ge=0, le=1)
    name: str = Field(min_length=1)
    sex: Literal["male", "female"]
    age: float | None = Field(default=None, ge=0, le=120)
    sibsp: int = Field(default=0, ge=0)
    parch: int = Field(default=0, ge=0)
    ticket: str = Field(min_length=1)
    fare: float | None = Field(default=None, ge=0)
    cabin: str | None = None
    embarked: Literal["C", "Q", "S"] | None = None
    boat: str | None = None
    body: int | None = Field(default=None, ge=1)
    home_dest: str | None = Field(default=None, alias="home.dest")

@app.get("/")
def inicio():
    return {
        "mensaje": "Bienvenido a la API del Titanic",
        "total_registros": len(pasajeros),
        "documentacion": "/docs"
    }

@app.get("/elements")
def listar_pasajeros(
    name: str = None,
    sex: str = None,
    pclass: int = Query(default=None, ge=1, le=3),
    survived: int = Query(default=None, ge=0, le=1),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100)
):
    resultado = pasajeros

    # Filtrar por nombre
    if name is not None:
        lista_filtrada = []

        for p in resultado:
            if name.lower() in p["name"].lower():
                lista_filtrada.append(p)

        resultado = lista_filtrada

    # Filtrar por sexo
    if sex is not None:
        lista_filtrada = []

        for p in resultado:
            if p["sex"] == sex:
                lista_filtrada.append(p)

        resultado = lista_filtrada

    # Filtrar por clase
    if pclass is not None:
        lista_filtrada = []

        for p in resultado:
            if p["pclass"] == pclass:
                lista_filtrada.append(p)

        resultado = lista_filtrada

    # Filtrar por supervivencia
    if survived is not None:
        lista_filtrada = []

        for p in resultado:
            if p["survived"] == survived:
                lista_filtrada.append(p)

        resultado = lista_filtrada

    # Aplicar paginación
    return resultado[skip:skip + limit]

# Consultar un pasajero por ID
@app.get("/elements/{id}")
def consultar_pasajero(id: int):

    for pasajero in pasajeros:
        if pasajero["id"] == id:
            return pasajero

    raise HTTPException(
        status_code=404,
        detail="Pasajero no encontrado"
    )

# Crear un nuevo pasajero
@app.post("/elements", status_code=201)
def crear_pasajero(pasajero: Pasajero):
    global siguiente_id

    nuevo_pasajero = pasajero.model_dump(by_alias=True)
    nuevo_pasajero["id"] = siguiente_id
    pasajeros.append(nuevo_pasajero)
    siguiente_id = siguiente_id + 1

    return nuevo_pasajero

# Eliminar un pasajero por ID
@app.delete("/elements/{id}")
def eliminar_pasajero(id: int):

    for pasajero in pasajeros:
        if pasajero["id"] == id:
            pasajeros.remove(pasajero)

            return {
                "mensaje": "Pasajero eliminado correctamente",
                "id": id
            }

    raise HTTPException(
        status_code=404,
        detail="Pasajero no encontrado"
    )