# TODO: Aquí debes escribir tu código
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing

#FASE 1: Carga y Preparación de Datos con Pandas
#1- Carga y Estructura
def load_data():
    dataset = fetch_california_housing(as_frame=True)
    df = dataset.frame.copy()
    return df

df_california = load_data()
st.title("California Housing Dataset")

#2 - Preparación Inicial (Pandas)
st.subheader("Primeras filas del dataset")
st.dataframe(df_california.head())

st.subheader("Tipos de datos por columna")
st.write(df_california.dtypes)

st.subheader("Valores faltantes por columna")
valores_nulos = df_california.isnull().sum()

if valores_nulos.sum() == 0:
    st.success("No existen valores faltantes en el dataset ")
else:
    st.warning("Existen valores faltantes:")
    st.write(valores_nulos[valores_nulos > 0])

# FASE 2: Análisis Descriptivo Interactivo (Streamlit Widgets)
# 1 - Sidebar de Control
st.sidebar.title("Filtros del Dataset")
st.sidebar.markdown("Controles para filtro de datos")

# 2 - Filtro por Estilo de Vivienda
edad_min = int(df_california["HouseAge"].min())
edad_max = int(df_california["HouseAge"].max())

rango_edad = st.sidebar.slider(
    "Rango de edad de las viviendas (HouseAge)",
    min_value=edad_min,
    max_value=edad_max,
    value=(edad_min, edad_max),
    step=1
)

# 3 - Filtro de Vecindario
lat_min = float(df_california["Latitude"].min())

latitud_usuario = st.sidebar.number_input(
    "Latitud mínima",
    min_value=round(lat_min, 2),
    max_value=50.0,
    value=round(lat_min, 2)
)

df_filtrado = df_california[
    (df_california["HouseAge"] >= rango_edad[0]) &
    (df_california["HouseAge"] <= rango_edad[1]) &
    (df_california["Latitude"] >= latitud_usuario)
]

# 4 - Resumen Descriptivo
st.subheader("Resultados del filtrado")

st.write(f"Cantidad de datos originales: {len(df_california)}")
st.write(f"Cantidad de datos filtrados: {len(df_filtrado)}")

st.subheader("Resumen del valor de vivienda (MedHouseVal)")

if len(df_filtrado) > 0:
    mediana = df_filtrado["MedHouseVal"].median()
    rango = df_filtrado["MedHouseVal"].max() - df_filtrado["MedHouseVal"].min()

    st.write(f"Mediana del valor: {mediana:.3f}")
    st.write(f"Rango (máx - mín): {rango:.3f}")
else:
    st.warning("No hay datos que cumplan con los filtros seleccionados.")

#Fase 3: Visualización Dinámica
#1- Gráfico de distribución del Target
st.subheader("Distribución del Valor de Vivienda (MedHouseVal)")

if len(df_filtrado) > 0:
    fig, ax = plt.subplots()

    ax.hist(df_filtrado["MedHouseVal"], bins=20, color="skyblue", edgecolor="black")
    ax.set_title("Distribución de MedHouseVal")
    ax.set_xlabel("Valor Medio de Vivienda (en cientos de miles USD)")
    ax.set_ylabel("Frecuencia")

    st.pyplot(fig)
else:
    st.warning("No hay datos suficientes para mostrar el histograma.")

#2- Gráfico de Dispersión
st.subheader("Relación entre Ingreso Medio y Valor de la Vivienda")

if len(df_filtrado) > 0:
    fig2, ax2 = plt.subplots()

    ax2.scatter(
        df_filtrado["MedInc"],
        df_filtrado["MedHouseVal"],
        color="skyblue",
        alpha=0.5

)

    ax2.set_title("Ingreso Medio vs Valor de Vivienda")
    ax2.set_xlabel("Ingreso Medio (MedInc)")
    ax2.set_ylabel("Valor Medio de Vivienda")

    st.pyplot(fig2)
else:
    st.warning("No hay datos suficientes para mostrar el scatter plot.")