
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
│   │   ├── db_2020.csv
│   │   └── db_2020_CLEAN.csv
│   ├── DataCleaning.py
│   ├── DataExploration.py
│   ├── DataImputation.py
│   ├── Question6.py
│   ├── pregunta_1_priorizacion.py
│   ├── pregunta_2_limitaciones_2020.py
│   ├── pregunta_3_concentracion.py
│   └── Pregunta_4_registros.py
│   └── Pregunta_5_porcentaje.py
├── logo_upy.png
└── README.md
```

## Preguntas resueltas en esta sección

| # | Pregunta | Script |
|---|---|---|
| 1 | ¿Cómo cambia la priorización de los municipios dependiendo de si el criterio es la proporción de viviendas sin acceso o el número de viviendas afectadas? | `DataProject/pregunta_1_priorizacion.py` |
| 2 | ¿Qué limitaciones surgen al utilizar datos de 2020 para tomar una decisión actual? | `DataProject/pregunta_2_limitaciones_2020.py` |
| 3 | ¿Qué municipios concentran el mayor número de viviendas sin acceso a internet? | `DataProject/pregunta_3_concentracion.py` |
| 4 | ¿Cómo se distinguen los registros estatales, municipales y por localidad, y cuáles son las implicaciones de mezclarlos en un cálculo? | `DataProject/Pregunta_4_registros.py` |
| 5 | ¿Qué diferencias existen entre el porcentaje de acceso de cada municipio y el porcentaje estatal? | `DataProject/pregunta_5_porcentaje.py` |
| 6 | ¿Coinciden los municipios con mayor proporción de hogares sin acceso a Internet con aquellos que tienen mayor volumen de hogares afectados? | `DataProject/Question6.py` |

## Requisitos

- Python 3.10 o superior (probado con Python 3.13)
- Librerías: `pandas`, `numpy`, `matplotlib`
- El archivo `conjunto_de_datos_ageb_urbana_31_cpv2020.csv` dentro del repositorio (viene incluido en la carpeta de datos)
- Para la Pregunta 4: `DataProject/Database/db_2020_CLEAN.csv` (base limpia, incluida en el repositorio)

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

**Pregunta 3:**

```
python pregunta_3_concentracion.py
```

**Pregunta 4:**

```
python Pregunta_4_registros.py
```

**Pregunta 5:**

```
python pregunta_5_porcentaje.py
```

**Pregunta 6:**

```
python Question6.py
```
Los scripts de las preguntas 1, 2, 3 y 6 buscan el CSV automáticamente en las carpetas del repositorio. Si no lo encuentran, abre el script y escribe la ruta completa en la variable `CSV_PATH` (al inicio del archivo), por ejemplo:

```python
CSV_PATH = r"C:\ruta\completa\conjunto_de_datos_ageb_urbana_31_cpv2020.csv"
```

El script de la Pregunta 4 lee `Database/db_2020_CLEAN.csv` (relativo a la carpeta del script) y, si no lo encuentra, busca `db_2020_CLEAN.csv` en la carpeta desde donde se ejecuta.

## Resultados que generan

| Script | Salida en consola | Archivos generados |
|---|---|---|
| Pregunta 1 | Rankings por proporción y por número de viviendas sin internet, correlación de Spearman, coincidencia en el Top 10 | `pregunta_1_resultado.csv`, `pregunta_1_priorizacion.png` |
| Pregunta 2 | Antigüedad y cobertura del dato, alcance de la variable de internet, sensibilidad de la priorización | `pregunta_2_sensibilidad.csv`, `pregunta_2_limitaciones_2020.png` |
| Pregunta 3 | Comprobaciones de calidad (faltantes, suma municipal = total estatal), Top 10 municipios por número de viviendas sin internet con su % del total estatal y % acumulado, municipios necesarios para reunir el 50% y el 80%, comprobación con `VIVPARH_CV` | `pregunta_3_resultado.csv`, `pregunta_3_concentracion.png` |
| Pregunta 4 | Clasificación de filas por nivel (estatal, municipal, localidad urbana, AGEB, manzana), suma de `POBTOT` con y sin filtrar nivel, cobertura municipio vs. localidades urbanas, consistencia entre niveles urbanos, distorsión de promedios (`GRAPROES`) y ejemplo con Mérida | `pregunta_4_niveles.csv`, `pregunta_4_municipios.csv`, `pregunta_4_registros.png` |
| Pregunta 5 | Comparación del porcentaje de acceso a internet por municipio frente al porcentaje estatal y brechas respecto al promedio | `pregunta_5_resultado.csv`,` pregunta_5_diferencias_estatal.png` |
| Pregunta 6 | Rankings del Top 10 por mayor % sin Internet y por mayor volumen sin Internet, coincidencia en el Top 10 y correlación de Pearson | `pregunta_6_resultado.csv`, `pregunta_6_comparacion.png` |

Los archivos se guardan en la carpeta desde donde se ejecuta el comando (excepto los de la Pregunta 4, que se guardan junto al script).

## Notas

- "Sin acceso" se define como viviendas particulares habitadas sin internet: `TVIVPARHAB - VPH_INTER`.
- Los datos son solo del ámbito urbano y las celdas confidenciales del INEGI (`*`) se tratan como valores faltantes.
- La simulación de la Pregunta 2 usa supuestos hipotéticos de cambio desde 2020 para medir sensibilidad; no son estimaciones reales. Se pueden ajustar en las constantes `CIERRE_BRECHA` y `CRECIM_VIVIENDAS`.
- La base de datos contiene filas de distintos niveles de agregación apiladas en la misma tabla (ver Pregunta 4). Antes de sumar o promediar, hay que filtrar por nivel.

## Hallazgo principal de la Pregunta 3

Yucatán tenía 318,943 viviendas sin internet en 2020. Mérida concentra 86,606 (27.2% del total estatal), seguida de Kanasín (6.7%), Tizimín (4.7%), Valladolid (3.9%) y Umán (3.1%). Solo 7 de los 106 municipios reúnen la mitad de las viviendas sin internet y el Top 10 reúne el 56.6%. Mérida encabeza la lista por su tamaño, no por su carencia: su porcentaje de viviendas sin internet (28.5%) es el más bajo del estado.

![Pregunta 3](DataProject/pregunta_3_concentracion.png)

## Hallazgo principal de la Pregunta 4

La base no trae una columna de nivel: los registros estatal, municipal, de localidad urbana, de AGEB y de manzana están apilados en la misma tabla y se distinguen por los códigos (0 = total) y por el texto de `NOM_LOC`.

| Nivel | Cómo identificarlo | Filas | Suma de `POBTOT` |
|---|---|---|---|
| Estatal | `MUN = 0` ("Total de la entidad") | 1 | 2,320,898 |
| Municipal | `LOC = 0` ("Total del municipio") | 106 | 2,320,898 |
| Localidad urbana | `AGEB = 0000` y `MZA = 0` | 133 | 2,034,973 |
| AGEB urbana | `AGEB ≠ 0000` y `MZA = 0` | 1,532 | 2,034,973 |
| Manzana | `MZA > 0` | 38,368 | 2,034,972 |

Implicaciones de mezclarlos en un cálculo:

- **Doble conteo:** sumar `POBTOT` sin filtrar nivel da 10,746,714, que es 4.63 veces la población real de Yucatán (2,320,898).
- **Cobertura distinta:** el municipio incluye población rural; localidad, AGEB y manzana solo cubren lo urbano (87.7% del estado). Quedan 285,925 personas (12.3%) fuera de los niveles urbanos. En Mérida, por ejemplo, el municipio suma 995,129 y sus 6 localidades urbanas 957,399.
- **Promedios distorsionados:** para `GRAPROES`, el valor oficial estatal es 9.59, la media simple de todas las filas da 8.60 y la media ponderada por población (solo manzanas) da 9.82. Los promedios no se suman ni se promedian entre niveles: hay que usar un solo nivel y ponderar por población.
- **Consistencia interna:** entre los niveles urbanos la diferencia es de solo 1 persona (manzanas: 2,034,972 vs. 2,034,973), probablemente por protección de confidencialidad de INEGI.

Recomendación: filtrar explícitamente por nivel antes de cualquier cálculo (por ejemplo `df[df.MZA > 0]` para análisis por manzana, o la fila municipal para totales completos).

![Pregunta 4](DataProject/pregunta_4_registros.png)

## Fuente de datos

INEGI, Censo de Población y Vivienda 2020. Principales resultados por AGEB y manzana urbana, Yucatán (entidad 31).


