import requests
import pandas as pd
import matplotlib.pyplot as plt

url = "http://127.0.0.1:8000"

todos_pasajeros = []

skip = 0
limit = 100

while True:

    parametros = {
        "skip": skip,
        "limit": limit
    }

    respuesta = requests.get(url + "/elements", params=parametros)

    respuesta.raise_for_status()

    datos = respuesta.json()

    if len(datos) == 0:
        break

    for pasajero in datos:
        todos_pasajeros.append(pasajero)

    print("Passatgers descarregats:", len(todos_pasajeros))

    skip = skip + limit

print("Total de passatgers descarregats:", len(todos_pasajeros))

# Convertir los datos en un DataFrame
df = pd.DataFrame(todos_pasajeros)

print("\nPrimers cinc passatgers:")
print(df.head())

print("\nDimensions del DataFrame:")
print(df.shape)

# Comprobar los valores nulos
print("\nValors nuls per columna:")
print(df.isnull().sum())

# Limpiar los valores nulos
mediana_edad = df["age"].median()
mediana_precio = df["fare"].median()

df["age"] = df["age"].fillna(mediana_edad)
df["fare"] = df["fare"].fillna(mediana_precio)
df["cabin"] = df["cabin"].fillna("Desconegut")
df["embarked"] = df["embarked"].fillna("Desconegut")
df["home.dest"] = df["home.dest"].fillna("Desconegut")

print("\nValors nuls després de la neteja:")
print(df.isnull().sum())

# Supervivencia según el sexo
supervivencia_sexo = df.groupby(["sex", "survived"]).size()
supervivencia_sexo = supervivencia_sexo.unstack()

print("\nSupervivència segons el sexe:")
print(supervivencia_sexo)

# Crear el panel de gráficos
fig, ejes = plt.subplots(1, 2, figsize=(12, 5))

# Gráfico de barras agrupadas
supervivencia_sexo.plot(
    kind="bar",
    ax=ejes[0],
    color=["red", "seagreen"]
)

ejes[0].set_title("Supervivència segons el sexe")
ejes[0].set_xlabel("Sexe")
ejes[0].set_ylabel("Nombre de passatgers")
ejes[0].legend(["No van sobreviure", "Van sobreviure"])

# Histograma de edades
ejes[1].hist(
    df["age"],
    bins=20,
    color="steelblue",
    edgecolor="black",
    label="Passatgers"
)

ejes[1].set_title("Distribució d'edats")
ejes[1].set_xlabel("Edat")
ejes[1].set_ylabel("Freqüència")
ejes[1].legend()

# Crear un pasajero de prueba
nuevo_pasajero = {
    "pclass": 1,
    "survived": 1,
    "name": "Passatger de prova",
    "sex": "male",
    "age": 25,
    "sibsp": 0,
    "parch": 0,
    "ticket": "PRUEBA001",
    "fare": 150,
    "cabin": "A10",
    "embarked": "S",
    "boat": "5",
    "body": None,
    "home.dest": "Barcelona"
}

respuesta_post = requests.post(
    url + "/elements",
    json=nuevo_pasajero
)

print("\nProva POST:")
print("Codi HTTP:", respuesta_post.status_code)
print(respuesta_post.json())

# Eliminar el pasajero de prueba
if respuesta_post.status_code == 201:

    pasajero_creado = respuesta_post.json()
    id_pasajero = pasajero_creado["id"]

    respuesta_delete = requests.delete(
        url + "/elements/" + str(id_pasajero)
    )

    print("\nProva DELETE:")
    print("Codi HTTP:", respuesta_delete.status_code)
    print(respuesta_delete.json())

else:
    print("No s'ha pogut crear el passatger")

# Ajustar y guardar los gráficos
plt.tight_layout()
plt.savefig("graficos.png")
plt.show()