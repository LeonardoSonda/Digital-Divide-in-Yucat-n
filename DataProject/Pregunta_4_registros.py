"""
Pregunta 4
¿Cómo se distinguen los registros estatales, municipales y por localidad,
y cuáles son las implicaciones de mezclarlos en un cálculo?

Base: db_2020_CLEAN.csv (Censo 2020, INEGI - Principales resultados por AGEB y manzana urbana, Yucatán)

Salidas:
  - pregunta_4_niveles.csv        -> resumen por nivel de registro
  - pregunta_4_municipios.csv     -> reconciliación municipio vs. suma de localidades urbanas
  - pregunta_4_registros.png      -> figura resumen
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
DB = BASE / "Database" / "db_2020_CLEAN.csv"
if not DB.exists():                      # por si se corre desde otra carpeta
    DB = Path("db_2020_CLEAN.csv")

df = pd.read_csv(DB, low_memory=False, encoding="utf-8-sig")
df["AGEB"] = df["AGEB"].astype(str).str.zfill(4)

# ---------------------------------------------------------------------------
# 1. Clasificar cada fila por su nivel de agregación
#    INEGI no trae una columna "nivel": se deduce de los códigos (0 = total)
# ---------------------------------------------------------------------------
def nivel(r):
    if r.MUN == 0:                         return "1. Estatal"
    if r.LOC == 0:                         return "2. Municipal"
    if r.AGEB == "0000" and r.MZA == 0:    return "3. Localidad urbana"
    if r.MZA == 0:                         return "4. AGEB urbana"
    return "5. Manzana"

df["NIVEL"] = df.apply(nivel, axis=1)

# Verificación contra la etiqueta textual de INEGI
etiquetas = {"1. Estatal": "Total de la entidad", "2. Municipal": "Total del municipio",
             "3. Localidad urbana": "Total de la localidad urbana",
             "4. AGEB urbana": "Total AGEB urbana"}
for niv, et in etiquetas.items():
    assert (df.loc[df.NIVEL == niv, "NOM_LOC"] == et).all(), niv

resumen = (df.groupby("NIVEL")
             .agg(filas=("POBTOT", "size"), suma_POBTOT=("POBTOT", "sum"))
             .reset_index())
resumen["pct_del_total_estatal"] = (resumen.suma_POBTOT / df.loc[df.MUN == 0, "POBTOT"].iloc[0] * 100).round(1)
resumen.to_csv(BASE / "pregunta_4_niveles.csv", index=False, encoding="utf-8-sig")

print("=" * 70)
print("1) NIVELES DE REGISTRO EN LA BASE")
print("=" * 70)
print(resumen.to_string(index=False))

# ---------------------------------------------------------------------------
# 2. Error de mezclar niveles: sumar todo
# ---------------------------------------------------------------------------
pob_estatal = int(df.loc[df.NIVEL == "1. Estatal", "POBTOT"].iloc[0])
suma_ingenua = int(df["POBTOT"].sum())
print("\n" + "=" * 70)
print("2) SUMAR POBTOT SIN FILTRAR NIVEL")
print("=" * 70)
print(f"Población estatal real (fila 'Total de la entidad'): {pob_estatal:>12,}")
print(f"Suma de TODAS las filas                             : {suma_ingenua:>12,}")
print(f"Factor de inflación                                 : {suma_ingenua / pob_estatal:>12.2f}x")

# ---------------------------------------------------------------------------
# 3. Los niveles NO son equivalentes: cobertura urbana vs. total municipal
#    Municipio = urbano + rural. Localidad/AGEB/manzana = solo urbano.
# ---------------------------------------------------------------------------
mun = df[df.NIVEL == "2. Municipal"][["MUN", "NOM_MUN", "POBTOT"]].rename(columns={"POBTOT": "pob_municipal"})
locs = df[df.NIVEL == "3. Localidad urbana"]
urb = locs.groupby("MUN").agg(pob_urbana_localidades=("POBTOT", "sum"),
                              n_localidades_urbanas=("LOC", "nunique")).reset_index()
rec = mun.merge(urb, on="MUN", how="left").fillna({"pob_urbana_localidades": 0, "n_localidades_urbanas": 0})
rec["pob_rural_residual"] = rec.pob_municipal - rec.pob_urbana_localidades
rec["pct_urbano"] = (rec.pob_urbana_localidades / rec.pob_municipal * 100).round(1)
rec.sort_values("pob_rural_residual", ascending=False).to_csv(
    BASE / "pregunta_4_municipios.csv", index=False, encoding="utf-8-sig")

pob_urb = int(locs.POBTOT.sum())
print("\n" + "=" * 70)
print("3) COBERTURA: MUNICIPIO vs. LOCALIDADES URBANAS")
print("=" * 70)
print(f"Suma de municipios                  : {int(mun.pob_municipal.sum()):>12,}  (= estatal: {mun.pob_municipal.sum() == pob_estatal})")
print(f"Suma de localidades urbanas         : {pob_urb:>12,}  ({pob_urb / pob_estatal:.1%} del estado)")
print(f"Población no cubierta (rural/resto) : {pob_estatal - pob_urb:>12,}  ({1 - pob_urb / pob_estatal:.1%})")
print(f"Municipios con >50% de pob. fuera de localidades urbanas: {(rec.pct_urbano < 50).sum()} de {len(rec)}")
print("\nTop 5 municipios por población no cubierta por la base urbana:")
print(rec.sort_values("pob_rural_residual", ascending=False).head(5)
      [["NOM_MUN", "pob_municipal", "pob_urbana_localidades", "pct_urbano"]].to_string(index=False))

# ---------------------------------------------------------------------------
# 4. Consistencia interna: ¿cada nivel suma lo mismo que el de arriba?
# ---------------------------------------------------------------------------
sum_ageb = int(df[df.NIVEL == "4. AGEB urbana"].POBTOT.sum())
sum_mza = int(df[df.NIVEL == "5. Manzana"].POBTOT.sum())
print("\n" + "=" * 70)
print("4) CONSISTENCIA ENTRE NIVELES URBANOS")
print("=" * 70)
print(f"Localidades urbanas : {pob_urb:>10,}")
print(f"Suma de AGEB        : {sum_ageb:>10,}  (dif. {sum_ageb - pob_urb:+d})")
print(f"Suma de manzanas    : {sum_mza:>10,}  (dif. {sum_mza - pob_urb:+d})")

# ---------------------------------------------------------------------------
# 5. Promedios/razones: mezclar niveles distorsiona también las medias
# ---------------------------------------------------------------------------
col = "GRAPROES"   # grado promedio de escolaridad
d = df[["NIVEL", "POBTOT", col]].copy()
d[col] = pd.to_numeric(d[col], errors="coerce")
d = d.dropna(subset=[col])
media_ingenua = d[col].mean()
mz = d[d.NIVEL == "5. Manzana"]
media_mza_simple = mz[col].mean()
media_mza_pond = (mz[col] * mz.POBTOT).sum() / mz.POBTOT.sum()
media_oficial_estatal = pd.to_numeric(df.loc[df.NIVEL == "1. Estatal", col]).iloc[0]
print("\n" + "=" * 70)
print(f"5) PROMEDIO DE {col} (grado promedio de escolaridad)")
print("=" * 70)
print(f"Valor oficial estatal (fila 'Total de la entidad')    : {media_oficial_estatal:.2f}")
print(f"Media simple de TODAS las filas (mezcla de niveles)   : {media_ingenua:.2f}")
print(f"Media simple solo de manzanas                         : {media_mza_simple:.2f}")
print(f"Media ponderada por POBTOT, solo manzanas             : {media_mza_pond:.2f}")
print("-> Los promedios no se suman ni se promedian entre niveles; hay que ponderar")
print("   por población y usar un solo nivel. Además, la base urbana no incluye lo rural.")

# ---------------------------------------------------------------------------
# 6. Ejemplo ilustrativo: Mérida
# ---------------------------------------------------------------------------
m = df[df.NOM_MUN == "Mérida"]
print("\n" + "=" * 70)
print("6) EJEMPLO: MÉRIDA, POBTOT POR NIVEL")
print("=" * 70)
print(m.groupby("NIVEL").POBTOT.agg(["size", "sum"]).rename(columns={"size": "filas", "sum": "suma_POBTOT"}).to_string())

# ---------------------------------------------------------------------------
# Figura
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(1, 2, figsize=(14, 5.5))

colores = ["#1f4e79", "#2e75b6", "#9dc3e6", "#c55a11", "#f4b183"]
b = ax[0].bar(resumen.NIVEL.str.replace(". ", ".\n", n=1, regex=False), resumen.suma_POBTOT / 1e6, color=colores)
ax[0].axhline(pob_estatal / 1e6, color="black", ls="--", lw=1)
ax[0].text(4.4, pob_estatal / 1e6 + 0.1, f"Población real: {pob_estatal/1e6:.2f} M", ha="right", fontsize=9)
for r, v in zip(b, resumen.suma_POBTOT / 1e6):
    ax[0].text(r.get_x() + r.get_width() / 2, v + 0.04, f"{v:.2f} M", ha="center", fontsize=9)
ax[0].set_ylabel("Suma de POBTOT (millones)")
ax[0].set_title("Cada nivel suma por separado la misma población\n(sumarlos juntos la multiplica)")
ax[0].text(0.5, 0.93, f"Suma de todas las filas: {suma_ingenua/1e6:.2f} M ({suma_ingenua/pob_estatal:.1f}x)",
           transform=ax[0].transAxes, ha="center", color="#c00000", fontsize=10, fontweight="bold")
ax[0].set_ylim(0, pob_estatal / 1e6 * 1.25)

top = rec.sort_values("pob_municipal", ascending=False).head(10).iloc[::-1]
ax[1].barh(top.NOM_MUN, top.pob_urbana_localidades / 1e3, color="#2e75b6", label="En localidades urbanas")
ax[1].barh(top.NOM_MUN, top.pob_rural_residual / 1e3, left=top.pob_urbana_localidades / 1e3,
           color="#f4b183", label="Resto (rural / no incluida en base urbana)")
ax[1].set_xlabel("Población (miles)")
ax[1].set_title("Municipio ≠ suma de localidades urbanas\n(10 municipios más poblados)")
ax[1].legend(loc="lower right", fontsize=8)

plt.tight_layout()
plt.savefig(BASE / "pregunta_4_registros.png", dpi=150)
print("\nArchivos generados: pregunta_4_niveles.csv, pregunta_4_municipios.csv, pregunta_4_registros.png")