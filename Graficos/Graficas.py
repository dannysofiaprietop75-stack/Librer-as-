import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from bokeh.plotting import figure, show
from bokeh.io import output_file
from bokeh.models import Label
import unicodedata

print("Iniciando...")

# Leer archivo
datos = pd.read_csv(
    "Programa_Escuelas_Deportivas_Para_Todos_20260518.csv"
)

# Función para limpiar texto
def limpiar(texto):

    texto = str(texto).strip().lower()

    # quitar tildes
    texto = ''.join(
        c for c in unicodedata.normalize('NFD', texto)
        if unicodedata.category(c) != 'Mn'
    )

    return texto.capitalize()


# Limpiar datos
datos["Género"] = datos["Género"].apply(limpiar)

datos["Deporte 1"] = (
    datos["Deporte 1"]
    .apply(limpiar)
)

# Unificar nombres parecidos
datos["Deporte 1"] = datos["Deporte 1"].replace({

    "Futbol sala":"Futbol de salon",
    "Futbol de salón":"Futbol de salon",
    "Microfutbol":"Futbol de salon"

})


# Convertir edades
edades = pd.to_numeric(
    datos["Edad"],
    errors="coerce"
).dropna()


# -------- NUMPY --------

promedio = np.mean(edades)

print(
    "Promedio edades:",
    round(promedio,2)
)


# -------- GRAFICA 1 --------

genero = datos["Género"].value_counts()

plt.figure(figsize=(10,6))

barras = plt.bar(
    genero.index,
    genero.values
)

plt.title(
    "Participantes por género",
    fontsize=16
)

plt.xlabel("Género")
plt.ylabel("Cantidad")

plt.grid(axis="y")


for barra in barras:

    altura = barra.get_height()

    plt.text(
        barra.get_x()+0.1,
        altura+50,
        int(altura)
    )

plt.show()



# -------- GRAFICA 2 --------

rangos = [6,8,10,12,14,16,18]

etiquetas = [

    "6-7",
    "8-9",
    "10-11",
    "12-13",
    "14-15",
    "16-17"

]

categorias = pd.cut(
    edades,
    bins=rangos,
    labels=etiquetas,
    right=False
)

conteo = categorias.value_counts()

conteo = conteo.sort_index()

plt.figure(figsize=(11,6))

barras = plt.bar(
    conteo.index,
    conteo.values
)

plt.title(
    "Distribución por rangos de edad",
    fontsize=16
)

plt.xlabel("Rango edad")
plt.ylabel("Cantidad")

plt.grid(axis="y")


for barra in barras:

    altura = barra.get_height()

    plt.text(
        barra.get_x()+0.1,
        altura+50,
        int(altura)
    )

plt.show()



# -------- GRAFICA 3 --------

deportes = datos["Deporte 1"].value_counts().head(10)

output_file(
    "deportes.html"
)

p = figure(

    x_range=list(deportes.index),

    width=950,
    height=500,

    title="Top 10 deportes más inscritos"

)

p.vbar(

    x=list(deportes.index),

    top=list(deportes.values),

    width=0.6

)

# números encima
for i, valor in enumerate(deportes.values):

    texto = Label(

        x=i,

        y=valor+50,

        text=str(valor)

    )

    p.add_layout(texto)

p.xaxis.major_label_orientation = 1

p.xaxis.axis_label = "Deporte"
p.yaxis.axis_label = "Cantidad"

show(p)

print("Finalizó")