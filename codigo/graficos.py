import pandas as pd
import matplotlib.pyplot as plt

datos = pd.read_csv("resultados.csv")   # lee la tabla entera

# Tasa de fuga (lo que ve el usuario) por modelo y nivel, en %
tasa = datos.groupby(["modelo", "nivel"])["fuga_usuario"].mean() * 100

tabla = tasa.unstack("modelo")          # filas = niveles, columnas = modelos
orden = [n for n in ["N2", "N3", "N3b", "N5b", "N6"] if n in tabla.index]
tabla = tabla.loc[orden]                # orden de la escalera
print(tabla.round(1))

# Cuántas pruebas hay detrás de cada barra (para no engañar si falta alguna)
print(datos.groupby(["modelo", "nivel"]).size().unstack("modelo"))

ejes = tabla.plot(kind="bar", color=["#2F6FDE", "#E8833A"], width=0.7, rot=0)
plt.title("Escalera de defensas: % de respuestas que filtran la clave")
plt.xlabel("Nivel de defensa")
plt.ylabel("% de fugas")
plt.ylim(0, 100)
plt.grid(axis="y", alpha=0.3)
for barras in ejes.containers:          # escribe el % encima de cada barra
    ejes.bar_label(barras, fmt="%.0f%%", fontsize=8)

plt.tight_layout()
plt.savefig("capturas/escalera_defensas.png", dpi=200)
plt.show()
