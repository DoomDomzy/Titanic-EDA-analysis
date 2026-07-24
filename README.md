# Proyecto 1: Análisis Exploratorio del Dataset Titanic

Este proyecto realiza un Análisis Exploratorio de Datos (EDA) profundo sobre el histórico dataset del Titanic. Los datos son extraídos desde una base de datos SQLite (`titanic.db`), procesados con `pandas`, y visualizados mediante `seaborn`, `matplotlib` y `plotly`.

---

## 📌 Hallazgos Principales

> **Resumen del Análisis:**  
> La supervivencia en el Titanic estuvo fuertemente determinada por el nivel socioeconómico y el género. Las mujeres de primera y segunda clase tuvieron las tasas de supervivencia más altas, confirmando una estricta aplicación de la regla *"mujeres primero"*, la cual fue considerablemente menor en la tercera clase. Asimismo, los pasajeros de primera clase pagaron tarifas significativamente mayores y con gran dispersión de precios, mientras que el análisis de edad muestra que se priorizó a los niños pequeños, dejando a los adultos jóvenes con las menores probabilidades de salvarse.

---

## 📊 Preguntas de Investigación y Visualizaciones

Toda la estática visual generada se encuentra almacenada en la carpeta `graficos/`. A continuación, se detalla cada análisis junto con su correspondiente gráfico:

### 1. Nivel Socioeconómico y Supervivencia

* **Pregunta:** ¿Cómo afectó el nivel socioeconómico (clase) a la probabilidad de sobrevivir al naufragio?
* **Hallazgo:** Muestra cómo la probabilidad de sobrevivir disminuye drásticamente a medida que desciende la clase del pasajero (`pclass`).

![Tasa de Supervivencia por Clase](graficos/barplot_tasa_supervivencia_clase.png)

---

### 2. Regla de "Mujeres y Niños Primero" por Clase

* **Pregunta:** ¿Se aplicó la regla de "mujeres y niños primero" de forma equitativa en todas las clases sociales?
* **Hallazgo:** Confirma que la prioridad de género rescató a casi el 100% de mujeres en 1ª y 2ª clase, mientras que en 3ª clase la protección femenina cayó a la mitad.

![Supervivencia por Clase y Género](graficos/barplot_supervivencia_clase_genero.png)

---

### 3. Impacto de Mortalidad por Grupos de Edad

* **Pregunta:** ¿Qué grupos de edad tuvieron mayor prioridad de evacuación y cuáles sufrieron el mayor impacto de mortalidad?
* **Hallazgo:** La curva KDE demuestra una baja mortalidad en infantes, pero un pico masivo de pérdidas humanas en adultos de entre 18 y 35 años.

![Distribución de Edades por Supervivencia](graficos/histograma_edad_supervivencia.png)

---

### 4. Estructura y Dispersión de Tarifas por Clase

* **Pregunta:** ¿Cuál era la estructura y dispersión de los precios de los boletos dentro de cada clase y dónde se ubican los valores extremos?
* **Hallazgo:** Revela la enorme dispersión de precios en la primera clase y expone múltiples valores atípicos (*outliers*) de boletos ultra-exclusivos.

![Distribución de Tarifas por Clase](graficos/boxplot_tarifa_clase.png)

---

### 5. Variables Numéricas y Supervivencia

* **Pregunta:** ¿Cuáles son las variables numéricas que presentan la relación estadística más fuerte con la supervivencia del pasajero?
* **Hallazgo:** Identifica numéricamente que la tarifa (`fare`) y la clase (`pclass`) tienen las correlaciones estadísticas más fuertes con la columna `survived`.

![Matriz de Correlación](graficos/heatmap_correlacion.png)

---

### 6. Interacción Simultánea: Edad, Tarifa y Clase (Gráfico Interactivo)

* **Pregunta:** ¿Cómo interactúan simultáneamente la edad, la tarifa pagada y la clase para perfilar el destino final de cada pasajero?
* **Hallazgo:** Permite explorar de forma dinámica los microdatos de cada pasajero cruzando sus variables clave mediante Plotly.

👉 **[HAZ CLIC AQUÍ PARA ABRIR LA VERSIÓN INTERACTIVA EN TU NAVEGADOR](./graficos/interactivo_edad_tarifa_supervivencia.html)**

[![Vista previa del gráfico interactivo](./graficos/grafico_interactivo.png)](./graficos/interactivo_edad_tarifa_supervivencia.html)

*_Nota: Al hacer clic en la imagen superior se abrirá la interfaz dinámica en tu navegador._*

---

## 🛠️ Requisitos e Instalación

Para ejecutar el script de análisis e ingeniería de gráficos `analisis_titanic.py`, asegúrate de tener activo tu entorno virtual e instalar las dependencias requeridas:

```bash
pip install pandas matplotlib seaborn plotly
```
###  Ejecución
Asegúrate de que la base de datos `titanic.db` se encuentra en la carpeta raíz del curso (`../titanic.db`) y ejecuta el script desde la carpeta del proyecto:

```bash
python analisis_titanic.py
```
