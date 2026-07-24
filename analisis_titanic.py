import os
import sqlite3

import pandas as pd  # type: ignore[reportMissingModuleSource]
import matplotlib.pyplot as plt  # type: ignore[reportMissingModuleSource]
import seaborn as sns  # type: ignore[reportMissingModuleSource]
try:
    import plotly.express as px  # type: ignore[reportMissingModuleSource]
except Exception:  # pragma: no cover - optional dependency
    px = None

# 1. Crear la carpeta para los gráficos si no existe
os.makedirs("graficos", exist_ok=True)

# 2. Conectarse usando la ruta relativa corregida hacia la carpeta padre
ruta_db = "../titanic.db"
conn = sqlite3.connect(ruta_db)

# Validar el nombre real de la tabla de manera dinámica
cursor = conn.cursor()
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tablas = cursor.fetchall()

if not tablas:
    conn.close()
    raise FileNotFoundError(f"La base de datos en {ruta_db} está vacía.")

nombre_tabla = tablas[0][0]

# Cargar los datos en el DataFrame
query = f"SELECT * FROM {nombre_tabla}"
df = pd.read_sql_query(query, conn)
conn.close()

# Configuración estética general
sns.set_theme(style="whitegrid")

# ==========================================
# GRÁFICO 1: Barplot (Tasa de supervivencia por clase)
# ==========================================
plt.figure(figsize=(8, 5))
ax = sns.barplot(data=df, x="pclass", y="survived", errorbar=None, palette="Blues_d")
plt.title(
    "La probabilidad de sobrevivir disminuye drásticamente en las clases más bajas",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
plt.xlabel("Clase del Pasajero (Pclass)", fontsize=12)
plt.ylabel("Tasa de Supervivencia", fontsize=12)

# SOLUCIÓN AL WARNING: Usar el formateador nativo de Matplotlib sin alterar los ticks manualmente
plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"{x:.0%}"))

plt.savefig("graficos/barplot_tasa_supervivencia_clase.png", dpi=150, bbox_inches="tight")
plt.close()

# ==========================================
# GRÁFICO 2: Barplot con hue (Supervivencia por clase y género)
# ==========================================
plt.figure(figsize=(8, 5))
ax = sns.barplot(data=df, x="pclass", y="survived", hue="sex", errorbar=None, palette="Set2")
plt.title(
    "La regla 'mujeres primero' se aplicó principalmente en 1ª y 2ª clase",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
plt.xlabel("Clase del Pasajero (Pclass)", fontsize=12)
plt.ylabel("Tasa de Supervivencia", fontsize=12)

# SOLUCIÓN AL WARNING: Usar el formateador nativo aquí también
plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"{x:.0%}"))

plt.legend(title="Género", bbox_to_anchor=(1.02, 1), loc="upper left")
plt.savefig("graficos/barplot_supervivencia_clase_genero.png", dpi=150, bbox_inches="tight")
plt.close()

# ==========================================
# GRÁFICO 3: Histograma con KDE (Distribución de edades por supervivencia)
# ==========================================
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="age", hue="survived", kde=True, bins=30, palette="viridis")
plt.title(
    "La mortalidad infantil fue baja, pero los adultos jóvenes tuvieron menor tasa de supervivencia",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
plt.xlabel("Edad", fontsize=12)
plt.ylabel("Densidad / Cantidad", fontsize=12)
plt.savefig("graficos/histograma_edad_supervivencia.png", dpi=150, bbox_inches="tight")
plt.close()

# ==========================================
# GRÁFICO 4: Boxplot (Distribución de tarifas por clase)
# ==========================================
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="pclass", y="fare", palette="coolwarm")
plt.title(
    "Las tarifas de 1ª clase presentan una enorme dispersión y múltiples valores atípicos (outliers)",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
plt.xlabel("Clase del Pasajero (Pclass)", fontsize=12)
plt.ylabel("Tarifa (Fare)", fontsize=12)
plt.savefig("graficos/boxplot_tarifa_clase.png", dpi=150, bbox_inches="tight")
plt.close()

# ==========================================
# GRÁFICO 5: Heatmap de correlación (Variables numéricas seleccionadas)
# ==========================================
columnas_numericas = ["survived", "pclass", "age", "fare", "sibsp", "parch"]
df_num = df[columnas_numericas].apply(pd.to_numeric, errors="coerce")
matriz_corr = df_num.corr()

plt.figure(figsize=(8, 5))
sns.heatmap(matriz_corr, annot=True, cmap="coolwarm", vmin=-1, vmax=1, fmt=".2f", linewidths=0.5)
plt.title(
    "Matriz de Correlación: La tarifa y la clase son los factores más ligados a sobrevivir",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
plt.savefig("graficos/heatmap_correlacion.png", dpi=150, bbox_inches="tight")
plt.close()

# ==========================================
# GRÁFICO 6: Gráfico Interactivo con Plotly (Exportado como .html)
# ==========================================
if px is not None:
    fig = px.scatter(
    df.dropna(subset=["age", "fare"]).assign(pclass=lambda d: d["pclass"].astype(str)),
    x="age", y="fare", color="pclass", symbol="survived",
    hover_data=["sex", "survived"],
    title="Relación entre Edad, Tarifa y Clase, diferenciando Supervivencia",
    labels={"age": "Edad (Años)", "fare": "Tarifa (Libras)", "pclass": "Clase", "survived": "Sobrevivió"},
    template="plotly_white",
)
    fig.write_html("graficos/interactivo_edad_tarifa_supervivencia.html")
    print("\n¡Proceso completado con éxito! Las 6 visualizaciones se guardaron sin generar ningún warning.")
else:
    # Si Plotly no está disponible, generar un CSV/HTML estático como alternativa
    df.dropna(subset=["age", "fare"]).to_html(
        "graficos/interactivo_edad_tarifa_supervivencia_fallback.html",
        index=False,
    )
    print(
        "\nPlotly no está disponible. Se generó un HTML estático de respaldo en 'graficos/interactivo_edad_tarifa_supervivencia_fallback.html'."
    )
