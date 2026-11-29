from pathlib import Path
import numpy as np
import pandas as pd

# 1. Cargar db_2020_CLEAN.csv de forma segura desde DataProject/Question4.py
BASE_DIR = Path(__file__).resolve().parent
csv_path = BASE_DIR / "Database" / "db_2020_CLEAN.csv"

df_clean = pd.read_csv(csv_path, low_memory=False)
df_clean.info()

# 2. Filtrar el nivel municipal (106 municipios: MUN > 0 y LOC == 0)
df_mun = df_clean[(df_clean["MUN"] > 0) & (df_clean["LOC"] == 0)][
    ["MUN", "NOM_MUN", "TVIVPARHAB", "VPH_INTER"]
].copy()

# Asegurar tipo numérico (por si quedaron nulos tras la limpieza/imputación)
for col in ["TVIVPARHAB", "VPH_INTER"]:
    df_mun[col] = pd.to_numeric(df_mun[col], errors="coerce")

# 3. Calcular viviendas sin Internet y porcentaje sin Internet
df_mun["VPH_NO_INTER"] = df_mun["TVIVPARHAB"] - df_mun["VPH_INTER"]
df_mun["PCT_NO_INTER"] = (df_mun["VPH_NO_INTER"] / df_mun["TVIVPARHAB"]) * 100

# 4. Top 10 por mayor % sin Internet vs. Top 10 por mayor cantidad absoluta sin Internet
top10_pct = (
    df_mun.sort_values("PCT_NO_INTER", ascending=False)
    .head(10)
    .reset_index(drop=True)
)
top10_abs = (
    df_mun.sort_values("VPH_NO_INTER", ascending=False)
    .head(10)
    .reset_index(drop=True)
)

print("\n=== Top 10 Mayor % sin Internet ===")
print(top10_pct[["NOM_MUN", "TVIVPARHAB", "VPH_NO_INTER", "PCT_NO_INTER"]])

print("\n=== Top 10 Mayor Volumen sin Internet ===")
print(top10_abs[["NOM_MUN", "TVIVPARHAB", "VPH_NO_INTER", "PCT_NO_INTER"]])

# 5. Coincidencia y correlación (estilo DataUnderstanding_BasicStats.ipynb)
coincidencia = set(top10_pct["NOM_MUN"]).intersection(set(top10_abs["NOM_MUN"]))
correlacion = df_mun["PCT_NO_INTER"].corr(df_mun["VPH_NO_INTER"])

print("\nMunicipios en común entre ambos Top 10:", coincidencia)
print("Cantidad de coincidentes:", len(coincidencia))
print(f"Correlación (PCT_NO_INTER vs VPH_NO_INTER): {correlacion:.4f}")

# 6. Gráficos básicos con pandas.DataFrame.plot (estilo Pandas_Plots.ipynb)
df_mun.plot(
    x="PCT_NO_INTER",
    y="VPH_NO_INTER",
    kind="scatter",
    title="Proporción (%) vs. Cantidad de Viviendas sin Internet por Municipio"
)

top10_abs.plot(
    x="NOM_MUN",
    y="VPH_NO_INTER",
    kind="bar",
    title="Top 10 Municipios con Mayor Cantidad de Viviendas sin Internet"
)