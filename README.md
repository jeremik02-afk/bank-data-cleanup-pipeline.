````markdown
# 🏦 Bank Data Cleanup Pipeline

Transforma datos financieros desordenados en información confiable.

**Bank Data Cleanup Pipeline** es un proyecto desarrollado para simular un proceso real de preparación de datos financieros. El sistema genera un conjunto de transacciones bancarias con inconsistencias intencionales y posteriormente ejecuta un proceso completo de limpieza, validación y análisis de la información.

El objetivo es obtener un dataset limpio, consistente y listo para ser utilizado en procesos de análisis y toma de decisiones.

---

## ✨ Características

- 📥 Generación automática de datos de transacciones bancarias.
- 🔍 Inspección inicial de la calidad de los datos.
- 🧹 Eliminación de registros duplicados.
- 📝 Normalización y corrección de información textual.
- 🔄 Estandarización de formatos de fechas y montos.
- ⚠️ Tratamiento de datos incompletos o inconsistentes.
- 💱 Conversión de montos a una moneda de referencia.
- 📊 Clasificación de transacciones según su valor.
- 📈 Generación de resúmenes y estadísticas operativas.
- 🚨 Detección de valores atípicos (Outliers) mediante el método IQR.
- 💾 Exportación de un dataset limpio y de un archivo independiente con los outliers.

---

## 🗂️ Arquitectura del Proyecto

```text
bank-data-cleanup-pipeline/
│
├── data/
│   └── transacciones_banco.csv
│
├── src/
│   ├── 01_generacion_datos.ipynb
│   └── 02_limpieza_datos.ipynb
│
├── output/
│   ├── transacciones_limpias.csv
│   └── outliers_transacciones.csv
│
├── docs/
│   ├── pseudocodigo_lab1.pdf
│   └── diagrama_flujo_lab1.png
│
├── .gitignore
└── README.md
````

---

## 📂 Descripción de carpetas

### `data/`

Contiene el dataset original utilizado durante el proceso de limpieza.

### `src/`

Contiene los notebooks encargados de generar los datos y ejecutar el proceso de limpieza y análisis.

### `output/`

Almacena los archivos generados durante el procesamiento:

* `transacciones_limpias.csv`
* `outliers_transacciones.csv`

### `docs/`

Contiene la documentación del proyecto, incluyendo pseudocódigo y diagramas de flujo.

---

## 🛠️ Tecnologías Utilizadas

* Visual Studio Code
* Python
* pandas
* NumPy
* Jupyter Notebook
* Git
* GitLab

---

## 📋 Requisitos

Instalar las siguientes dependencias:

* Python
* pandas
* NumPy
* Jupyter Lab

También puede instalarse mediante:

```bash
pip install pandas numpy jupyterlab
```

---

## ℹ️ Instrucciones de Uso

1. Clonar el repositorio.

```bash
git clone <https://gitlab.com/big-data-itse/bank-data-cleanup-pipeline.git>
```

2. Acceder a la carpeta del proyecto.

```bash
cd bank-data-cleanup-pipeline
```

3. Ejecutar `01_generacion_datos.ipynb` para generar el dataset.

4. Ejecutar `02_limpieza_datos.ipynb` para realizar el proceso de limpieza y análisis.

5. Consultar los archivos generados en la carpeta `output/`.

---

## 🚀 Flujo de la Aplicación

El proyecto se ejecuta en dos etapas principales.

### 1. Generación de datos

Se crea un conjunto de transacciones bancarias que incluye situaciones comunes encontradas en datos reales, como:

* Valores faltantes.
* Registros duplicados.
* Diferentes formatos de fecha.
* Inconsistencias en textos.
* Errores de captura.

### 2. Limpieza y análisis

Posteriormente el sistema:

* Inspecciona la calidad de los datos.
* Elimina registros duplicados.
* Corrige inconsistencias.
* Estandariza formatos.
* Completa información faltante cuando es posible.
* Descarta registros inválidos.
* Crea nuevas variables derivadas.
* Genera indicadores y estadísticas de resumen.
* Detecta valores atípicos utilizando el método IQR.
* Exporta un dataset limpio.
* Exporta un archivo independiente con los outliers detectados.

---

## 📊 Resultado Esperado

Al finalizar el proceso se generan los siguientes archivos:

```text
output/
├── transacciones_limpias.csv
└── outliers_transacciones.csv
```

Estos archivos contienen información consistente y preparada para análisis financieros posteriores.

---

## 🎯 Casos de Uso

* Prácticas de limpieza de datos.
* Aprendizaje de Python y pandas.
* Proyectos académicos de Big Data.
* Preparación de datos para análisis financiero.

---

## 👥 Autores

Desarrollado por:

* Alexis Castillo
* Jeremik Gittens
* Hindur González
* Juan Dabid Solis
* José Muñoz
* Grethel Halphen

---

Proyecto académico de **Big Data y Ciencia de Datos**.

```
```

