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
- 💾 Exportación del dataset limpio y de un archivo independiente con los outliers.

---

## 🗂️ Arquitectura del Proyecto

```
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
```

---

## 📂 Descripción de Carpetas

### 📁 data/

Contiene el dataset original utilizado durante el proceso de limpieza.

### 📁 src/

Contiene los notebooks encargados de generar los datos y ejecutar el proceso de limpieza y análisis.

### 📁 output/

Almacena los archivos generados por el pipeline:

- `transacciones_limpias.csv`
- `outliers_transacciones.csv`

### 📁 docs/

Contiene la documentación del proyecto, incluyendo el pseudocódigo y el diagrama de flujo.

---

## 🛠️ Tecnologías Utilizadas

- Visual Studio Code
- Python
- pandas
- NumPy
- Jupyter Notebook
- Git
- GitLab

---

## 📋 Requisitos

Instalar las siguientes herramientas y librerías:

- Python
- pandas
- NumPy
- JupyterLab

También puedes instalar las dependencias ejecutando:

```
python -m pip install -r requirements.txt
```

---

## ▶️ Instrucciones de Uso

1. Clonar el repositorio.

```
git clone https://github.com/jeremik02-afk/bank-data-cleanup-pipeline..git bank-data-cleanup-pipeline
```

2. Entrar a la carpeta del proyecto.

```
cd bank-data-cleanup-pipeline
```

3. Ejecutar el notebook **01_generacion_datos.ipynb** para generar el dataset.

4. Ejecutar el notebook **02_limpieza_datos.ipynb** para realizar el proceso de limpieza y análisis.

5. Los archivos generados estarán disponibles en la carpeta:

```
output/
```

---

## Ejecución de portafolio (CLI o Docker)

Desde la raíz, con pandas y NumPy instalados, ejecuta `python run_pipeline.py --output output`. El programa ejecuta los notebooks originales en un espacio temporal y copia únicamente los CSV resultantes a la ruta indicada. Los datos de entrada son sintéticos.

```bash
docker build -t bank-cleanup .
docker run --rm -v "$PWD/output:/output" bank-cleanup
```

## Verificación automatizada

Ejecuta `python -m unittest discover -s tests -v` desde la raíz. La prueba genera datos sintéticos en un directorio temporal, ejecuta ambos notebooks y comprueba IDs únicos, fechas válidas, montos no negativos y salida de outliers. No sobrescribe los archivos del repositorio. Las tasas de cambio son fijas y didácticas, no cotizaciones actuales.

## 🚀 Flujo de la Aplicación

El proyecto se desarrolla en dos etapas principales.

### 1️⃣ Generación de Datos

Se crea un conjunto de transacciones bancarias con situaciones comunes encontradas en datos reales, como:

- Valores faltantes.
- Registros duplicados.
- Diferentes formatos de fecha.
- Inconsistencias en textos.
- Errores de captura.

### 2️⃣ Limpieza y Análisis

Posteriormente el sistema:

- Inspecciona la calidad de los datos.
- Elimina registros duplicados.
- Corrige inconsistencias de texto.
- Convierte fechas y montos al formato adecuado.
- Trata valores faltantes.
- Crea nuevas variables derivadas.
- Genera estadísticas descriptivas.
- Detecta valores atípicos mediante el método IQR.
- Exporta el dataset limpio.
- Exporta un archivo independiente con los outliers detectados.

---

## 📊 Resultado Esperado

Al finalizar el proceso se generan los siguientes archivos:

```
output/
├── transacciones_limpias.csv
└── outliers_transacciones.csv
```

Estos archivos contienen información consistente y preparada para análisis financieros posteriores.

---

## 🎯 Casos de Uso

- Prácticas de limpieza de datos con Python.
- Aprendizaje de pandas y NumPy.
- Proyectos académicos de Big Data.
- Preparación de datos para análisis financiero.

---

## 👥 Autores

Desarrollado por:

- Alexis Castillo
- Jeremik Gittens
- Hindur González
- Juan Dabid Solis
- José Muñoz
- Grethel Halphen

Proyecto académico de Big Data y Ciencia de Datos.

