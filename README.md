# Digital-Divide-in-Yucat-n
<p align="center">
  <img src="logo_upy.png" alt="Logo Universidad Politécnica de Yucatán" width="180">
</p>

# Digital Divide in Yucatán

**Universidad Politécnica de Yucatán**
Ingeniería en Datos e Inteligencia Artificial

Análisis de la brecha digital en Yucatán con datos del Censo de Población y Vivienda 2020 (INEGI), a nivel AGEB y manzana urbana.

## Integrantes

| Nombre | Matrícula |
|---|---|
| Leonardo Ulises Sonda Tec | 2509192 |
| Iker Santiago Pasos Soberanis | 2509153 |
| Luis Gerardo Escalante Velázquez | 2509074 |
| Iván Fernando Rivas Suárez | 2509214 |
| Christian Enrique Tejeda Chan | 2509199 |
| Jose Luis Cetina Garcia | 2509053 |
| Armando Alberto Rivas Quevedo | 2409211 |

## Estructura del repositorio

```
Digital-Divide-in-Yucat-n/
├── ageb_mza_urbana_31_cpv2020_csv/
│   └── ageb_mza_urbana_31_cpv2020/
│       ├── conjunto_de_datos/   -> conjunto_de_datos_ageb_urbana_31_cpv2020.csv
│       ├── diccionario_de_datos/
│       └── metadatos/
├── DataProject/
│   ├── Database/
│   ├── DataCleaning.py
│   ├── DataExploration.py
│   ├── DataImputation.py
│   ├── Question4.py
│   ├── pregunta_1_priorizacion.py
│   └── pregunta_2_limitaciones_2020.py
├── logo_upy.png
└── README.md
```

## Preguntas resueltas en esta sección

| # | Pregunta | Script |
|---|---|---|
| 1 | ¿Cómo cambia la priorización de los municipios dependiendo de si el criterio es la proporción de viviendas sin acceso o el número de viviendas afectadas? | `DataProject/pregunta_1_priorizacion.py` |
| 2 | ¿Qué limitaciones surgen al utilizar datos de 2020 para tomar una decisión actual? | `DataProject/pregunta_2_limitaciones_2020.py` |
| 4 | ¿Coinciden los municipios con mayor proporción de hogares sin acceso a Internet con aquellos que tienen mayor volumen de hogares afectados? | `DataProject/Question4.py` |

## Requisitos

- Python 3.10 o superior (probado con Python 3.13)
- Librerías: `pandas`, `numpy`, `matplotlib`
- El archivo `conjunto_de_datos_ageb_urbana_31_cpv2020.csv` dentro del repositorio (viene incluido en la carpeta de datos)

Instalación de las librerías:

```
python -m pip install pandas numpy matplotlib
```

> Si tienes varios Python instalados, usa el mismo `python` para instalar y para ejecutar los scripts.

## Cómo ejecutar

Clonar el repositorio y entrar a la carpeta del proyecto:

```
git clone https://github.com/LeonardoSonda/Digital-Divide-in-Yucat-n
cd Digital-Divide-in-Yucat-n/DataProject
```

**Pregunta 1:**

```
python pregunta_1_priorizacion.py
```

**Pregunta 2:**

```
python pregunta_2_limitaciones_2020.py
```
**Pregunta 4:**

```
python Question4.py
```
Los scripts buscan el CSV automáticamente en las carpetas del repositorio. Si no lo encuentran, abre el script y escribe la ruta completa en la variable `CSV_PATH` (al inicio del archivo), por ejemplo:

```python
CSV_PATH = r"C:\ruta\completa\conjunto_de_datos_ageb_urbana_31_cpv2020.csv"
```

## Resultados que generan

| Script | Salida en consola | Archivos generados |
|---|---|---|
| Pregunta 1 | Rankings por proporción y por número de viviendas sin internet, correlación de Spearman, coincidencia en el Top 10 | `pregunta_1_resultado.csv`, `pregunta_1_priorizacion.png` |
| Pregunta 2 | Antigüedad y cobertura del dato, alcance de la variable de internet, sensibilidad de la priorización | `pregunta_2_sensibilidad.csv`, `pregunta_2_limitaciones_2020.png` |
| Pregunta 4 | Rankings del Top 10 por mayor % sin Internet y por mayor volumen sin Internet, coincidencia en el Top 10 y correlación de Pearson | `pregunta_4_resultado.csv`, `pregunta_4_comparacion.png` |

Los archivos se guardan en la carpeta desde donde se ejecuta el comando.

## Notas

- "Sin acceso" se define como viviendas particulares habitadas sin internet: `TVIVPARHAB - VPH_INTER`.
- Los datos son solo del ámbito urbano y las celdas confidenciales del INEGI (`*`) se tratan como valores faltantes.
- La simulación de la Pregunta 2 usa supuestos hipotéticos de cambio desde 2020 para medir sensibilidad; no son estimaciones reales. Se pueden ajustar en las constantes `CIERRE_BRECHA` y `CRECIM_VIVIENDAS`.

## Fuente de datos

INEGI, Censo de Población y Vivienda 2020. Principales resultados por AGEB y manzana urbana, Yucatán (entidad 31).