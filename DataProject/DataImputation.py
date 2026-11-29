import numpy as np
import pandas as pd

df = pd.read_csv(
    "Digital-Divide-in-Yucat-n/DataProject/Database/db_2020_CLEAN.csv",
    low_memory=False 
)
mediana = df["VPH_INTER"].median()
df["VPH_INTER"] = df["VPH_INTER"].fillna(mediana)

# Identificar el registro estatal
estado = df[
    (df["MUN"] == 0) &
    (df["LOC"] == 0) &
    (df["AGEB"] == "0000") &
    (df["MZA"] == 0)
]

# Identificar registros municipales
municipios = df[
    (df["MUN"] != 0) &
    (df["LOC"] == 0) &
    (df["AGEB"] == "0000") &
    (df["MZA"] == 0)
].copy()

print("Municipios encontrados:", len(municipios))

print(
    municipios[
        ["MUN", "NOM_MUN", "TOTHOG", "VIVPARH_CV", "VPH_INTER"]
    ].head()
)

#TablaDeTrabajo Resumida
analisis=municipios[
    [
                "MUN",
        "NOM_MUN",
        "TOTHOG",
        "VIVPARH_CV",
        "VPH_INTER",
        "VPH_SINCINT"
    ]
].copy()
print("TTABLA DE TRABAJO:")
print(analisis.head)
#CALCULAR VIVIENDAS SIN INTERNET
analisis["SIN_INTERNET"]=(
    analisis["VIVPARH_CV"] -
    analisis["VPH_INTER"]
)
#CALCULAR PORCENTAJE DE ACCESO
analisis["PORC_INTERNET"]=(
    analisis["VPH_INTER"] /
    analisis["VIVPARH_CV"]
) * 100
#CALCULAR PORCENTAJE SIN INTERNET
analisis["PORC_SIN_INTERNET"] = (
    analisis["SIN_INTERNET"] /
    analisis["VIVPARH_CV"]
) * 100
#protegernos de divisiones entre 0 (evitar crahseos w)
analisis["PORC_INTERNET"] = np.where(
    analisis["VIVPARH_CV"] > 0,
    analisis["VPH_INTER"] / analisis["VIVPARH_CV"] * 100,
    np.nan
)
print("Columnas Existentes:")
print(analisis.columns.tolist())

#C&P
# Revisar valores negativos
print(
    analisis[
        analisis["SIN_INTERNET"] < 0
    ]
)
# Revisar porcentajes fuera del rango esperado
print(
    analisis[
        (analisis["PORC_INTERNET"] < 0) |
        (analisis["PORC_INTERNET"] > 100)
    ]
)
# Mostrar estadísticas generales
print(
    analisis[
        ["PORC_INTERNET", "PORC_SIN_INTERNET", "SIN_INTERNET"]
    ].describe()
)