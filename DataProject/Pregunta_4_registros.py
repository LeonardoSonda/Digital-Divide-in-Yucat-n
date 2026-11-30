# Pregunta 4
# ¿Cómo se distinguen los registros estatales, municipales y por localidad,
# y cuáles son las implicaciones de mezclarlos en un cálculo?

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------------------------------
# Cargar los datos
# ---------------------------------------------------------------
df = pd.read_csv('Database/db_2020_CLEAN.csv', encoding='utf-8-sig', low_memory=False)
df['AGEB'] = df['AGEB'].astype(str).str.zfill(4)   # para conservar los ceros (0000, 0107...)

print(df.shape)
df[['MUN', 'NOM_MUN', 'LOC', 'NOM_LOC', 'AGEB', 'MZA', 'POBTOT']].head(8)

# ---------------------------------------------------------------
# 1. Distinguir los registros
# La base no trae una columna de "nivel", pero NOM_LOC dice cuando
# una fila es un total. Se confirma con los códigos (0 = total).
# ---------------------------------------------------------------
print('\n--- 1. Tipos de registro según NOM_LOC ---')
print(df['NOM_LOC'].str.startswith('Total').sum(), 'filas son totales')
print(df[df['NOM_LOC'].str.startswith('Total')]['NOM_LOC'].value_counts())

# Se crea la columna NIVEL con condiciones (de arriba hacia abajo)
df['NIVEL'] = 'Manzana'
df.loc[df['MZA'] == 0, 'NIVEL'] = 'AGEB urbana'
df.loc[(df['MZA'] == 0) & (df['AGEB'] == '0000'), 'NIVEL'] = 'Localidad urbana'
df.loc[df['LOC'] == 0, 'NIVEL'] = 'Municipal'
df.loc[df['MUN'] == 0, 'NIVEL'] = 'Estatal'

orden = ['Estatal', 'Municipal', 'Localidad urbana', 'AGEB urbana', 'Manzana']

print('\n--- Filas por nivel ---')
print(df['NIVEL'].value_counts()[orden])

# ---------------------------------------------------------------
# 2. ¿Cuánta población suma cada nivel?
# ---------------------------------------------------------------
pob_estatal = df[df['NIVEL'] == 'Estatal']['POBTOT'].iloc[0]

niveles = df.groupby('NIVEL')['POBTOT'].agg(['count', 'sum']).loc[orden]
niveles.columns = ['filas', 'suma_POBTOT']
niveles['pct_del_estado'] = (niveles['suma_POBTOT'] / pob_estatal * 100).round(1)

print('\n--- 2. Suma de POBTOT por nivel ---')
print(niveles)
niveles.to_csv('pregunta_4_niveles.csv', encoding='utf-8-sig')

# ---------------------------------------------------------------
# 3. ¿Qué pasa si se mezclan los niveles? (Doble conteo)
# ---------------------------------------------------------------
suma_mezclada = df['POBTOT'].sum()

print('\n--- 3. Sumar todas las filas sin filtrar ---')
print('Población real del estado :', pob_estatal)
print('Suma de todas las filas   :', suma_mezclada)
print('Veces que se infla        :', round(suma_mezclada / pob_estatal, 2))

# ---------------------------------------------------------------
# 4. Municipio vs. localidades urbanas
# El municipio incluye población rural; localidad/AGEB/manzana solo urbana.
# ---------------------------------------------------------------
municipal = df[df['NIVEL'] == 'Municipal'][['MUN', 'NOM_MUN', 'POBTOT']]
municipal = municipal.rename(columns={'POBTOT': 'pob_municipal'})

urbana = df[df['NIVEL'] == 'Localidad urbana'].groupby('MUN')['POBTOT'].sum().reset_index()
urbana = urbana.rename(columns={'POBTOT': 'pob_urbana'})

mun = municipal.merge(urbana, on='MUN', how='left')
mun['pob_urbana'] = mun['pob_urbana'].fillna(0)
mun['pob_resto'] = mun['pob_municipal'] - mun['pob_urbana']
mun['pct_urbano'] = (mun['pob_urbana'] / mun['pob_municipal'] * 100).round(1)
mun.sort_values('pob_resto', ascending=False).to_csv('pregunta_4_municipios.csv', index=False, encoding='utf-8-sig')

pob_urbana_total = mun['pob_urbana'].sum()
print('\n--- 4. Municipio vs. localidades urbanas ---')
print('Suma de municipios        :', mun['pob_municipal'].sum(), '(igual al estatal)')
print('Suma de loc. urbanas      :', pob_urbana_total, '->', round(pob_urbana_total / pob_estatal * 100, 1), '% del estado')
print('Población fuera de la base urbana (rural):', pob_estatal - pob_urbana_total)
print('\nMunicipios con más población fuera de localidades urbanas:')
print(mun.sort_values('pob_resto', ascending=False).head(5))

# ---------------------------------------------------------------
# 5. Consistencia entre niveles urbanos
# ---------------------------------------------------------------
print('\n--- 5. Los niveles urbanos deben sumar lo mismo ---')
print(niveles.loc[['Localidad urbana', 'AGEB urbana', 'Manzana'], 'suma_POBTOT'])

# ---------------------------------------------------------------
# 6. Efecto en un promedio (grado promedio de escolaridad)
# ---------------------------------------------------------------
df['GRAPROES'] = pd.to_numeric(df['GRAPROES'], errors='coerce')
manzanas = df[(df['NIVEL'] == 'Manzana') & df['GRAPROES'].notna()]

oficial = df[df['NIVEL'] == 'Estatal']['GRAPROES'].iloc[0]
media_mezclada = df['GRAPROES'].mean()
media_manzanas = manzanas['GRAPROES'].mean()
media_ponderada = np.average(manzanas['GRAPROES'], weights=manzanas['POBTOT'])

print('\n--- 6. Grado promedio de escolaridad (GRAPROES) ---')
print('Valor oficial estatal             :', round(oficial, 2))
print('Media de todas las filas mezcladas:', round(media_mezclada, 2))
print('Media simple solo manzanas        :', round(media_manzanas, 2))
print('Media ponderada por POBTOT (manzanas):', round(media_ponderada, 2))

# ---------------------------------------------------------------
# 7. Ejemplo: Mérida
# ---------------------------------------------------------------
print('\n--- 7. Ejemplo: Mérida ---')
print(df[df['NOM_MUN'] == 'Mérida'].groupby('NIVEL')['POBTOT'].agg(['count', 'sum']).loc[orden[1:]])

# ---------------------------------------------------------------
# Gráficas
# ---------------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(14, 5.5))

# Gráfica 1: suma de POBTOT por nivel
(niveles['suma_POBTOT'] / 1e6).plot(kind='bar', ax=axes[0], color='steelblue', rot=0)
axes[0].axhline(pob_estatal / 1e6, color='black', linestyle='--')
axes[0].set_title('Suma de POBTOT por nivel\n(sumar todos juntos da %.2f M = %.1fx)' % (suma_mezclada / 1e6, suma_mezclada / pob_estatal))
axes[0].set_ylabel('Millones de personas')
axes[0].set_xlabel('')
axes[0].tick_params(axis='x', labelsize=8)

# Gráfica 2: top 10 municipios, urbano vs. resto
top10 = mun.sort_values('pob_municipal', ascending=False).head(10).set_index('NOM_MUN')
(top10[['pob_urbana', 'pob_resto']] / 1000).iloc[::-1].plot(
    kind='barh', stacked=True, ax=axes[1], color=['steelblue', 'orange'])
axes[1].set_title('Municipio vs. localidades urbanas\n(10 municipios más poblados)')
axes[1].set_xlabel('Miles de personas')
axes[1].set_ylabel('')
axes[1].legend(['Localidades urbanas', 'Resto (rural)'])

plt.tight_layout()
plt.savefig('pregunta_4_registros.png', dpi=150)
plt.show() 