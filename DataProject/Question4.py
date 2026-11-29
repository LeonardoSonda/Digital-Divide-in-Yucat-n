import zipfile
import numpy as np
import pandas as pd

# 1. Cargar los datos desde el archivo ZIP (estilo Weather_Case_Study.ipynb)
with zipfile.ZipFile('ageb_mza_urbana_31_cpv2020_csv.zip', 'r') as z:
    with z.open('ageb_mza_urbana_31_cpv2020/conjunto_de_datos/conjunto_de_datos_ageb_urbana_31_cpv2020.csv') as f:
        df_raw = pd.read_csv(f, low_memory=False)

# 2. Filtrar únicamente el nivel municipal (106 municipios: MUN > 0 y LOC == 0)
df_mun = df_raw[(df_raw['MUN'] > 0) & (df_raw['LOC'] == 0)][
    ['MUN', 'NOM_MUN', 'TVIVPARHAB', 'VPH_INTER']
].copy()

# Reemplazar códigos especiales ('*', 'N/D') por NaN y convertir a numérico (estilo Weather_Case_Study.ipynb)
placeholders = ['*', 'N/D']
df_mun[['TVIVPARHAB', 'VPH_INTER']] = df_mun[['TVIVPARHAB', 'VPH_INTER']].replace(placeholders, np.nan)
df_mun['TVIVPARHAB'] = pd.to_numeric(df_mun['TVIVPARHAB'])
df_mun['VPH_INTER'] = pd.to_numeric(df_mun['VPH_INTER'])

# 3. Calcular variables derivadas (viviendas sin internet y porcentaje sin internet)
df_mun['VPH_NO_INTER'] = df_mun['TVIVPARHAB'] - df_mun['VPH_INTER']
df_mun['PCT_NO_INTER'] = (df_mun['VPH_NO_INTER'] / df_mun['TVIVPARHAB']) * 100

# 4. Obtener los Top 10 por mayor proporción (%) y por mayor volumen absoluto
top10_pct = df_mun.sort_values('PCT_NO_INTER', ascending=False).head(10).reset_index(drop=True)
top10_abs = df_mun.sort_values('VPH_NO_INTER', ascending=False).head(10).reset_index(drop=True)

print("=== TOP 10 MAYOR % SIN INTERNET ===")
display(top10_pct[['NOM_MUN', 'TVIVPARHAB', 'VPH_NO_INTER', 'PCT_NO_INTER']])

print("\n=== TOP 10 MAYOR VOLUMEN SIN INTERNET ===")
display(top10_abs[['NOM_MUN', 'TVIVPARHAB', 'VPH_NO_INTER', 'PCT_NO_INTER']])

# 5. Coincidencia entre ambos Top 10 y correlación (estilo DataUnderstanding_BasicStats.ipynb)
coincidencia = set(top10_pct['NOM_MUN']).intersection(set(top10_abs['NOM_MUN']))
correlacion = df_mun['PCT_NO_INTER'].corr(df_mun['VPH_NO_INTER'])

print("\nMunicipios coincidentes en ambos Top 10:", coincidencia)
print("Cantidad de coincidentes:", len(coincidencia))
print(f"Correlación entre % sin Internet y cantidad sin Internet (r): {correlacion:.4f}")

# 6. Gráfico de dispersión (estilo Pandas_Plots.ipynb)
df_mun.plot(
    x='PCT_NO_INTER',
    y='VPH_NO_INTER',
    kind='scatter',
    title='Proporción (%) vs. Cantidad Absoluta de Viviendas sin Internet'
)