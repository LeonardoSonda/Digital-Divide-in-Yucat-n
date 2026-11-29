import numpy as np
import pandas as pd

df = pd.read_csv(
    "Digital-Divide-in-Yucat-n/DataProject/Database/db_2020.csv",
    low_memory=False 
)

#Mostrar primeras filas, dimensiones, nombres de columnas e info general!
print(df.head())
print(df.shape)
print(df.columns)
df.info()

#Contar valores NULOS y mostrar solo columnas con valores FALTANTES
missing= df.isnull().sum()
print(missing[missing>0])

#Contar datos faltantes "*" por columna
for columna in df.columns:
    cantidad= (df[columna] == "*").sum()
    if cantidad > 0:
        print(columna, cantidad)

#Contar datos duplicados
print("Duplicados:"), df.duplicated().sum()

