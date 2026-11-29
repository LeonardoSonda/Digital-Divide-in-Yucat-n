import numpy as np
import pandas as pd

df = pd.read_csv(
    "Digital-Divide-in-Yucat-n/DataProject/Database/db_2020.csv",
    low_memory=False 
)

#Reemplazar asteriscos por NaN
df = df.replaced("*", np.nan)
#Si los valores no se pueden convertir en Numeros,
#Se convierten en NaN para no detener el programa
columnas_numericas = [
    "TOTHOG",
    "VIVPARH_CV",
    "VPH_INTER",
    "VPH_SINCINT"
]
for columna in columnas_numericas:
    df[columna]= pd.to_numeric(
        df[columna],
        errors="coerce"
    )

#Guardar DATASET Limpio
df.to_csv(
    "Digital-Divide-in-Yucat-n/DataProject/Database/db_2020_CLEAN.csv",
    index=False,
    encoding="utf-8-sig"
)
print("DATASET LIMPIO GUARDADO EN CAPETA 'DATABASE'")