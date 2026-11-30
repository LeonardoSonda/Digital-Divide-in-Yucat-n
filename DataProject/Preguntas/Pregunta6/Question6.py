from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. Cargar db_2020_CLEAN.csv desde la estructura del repositorio
BASE_DIR = Path(__file__).resolve().parent
csv_path = BASE_DIR / "Database" / "db_2020_CLEAN.csv"

df_clean = pd.read_csv(csv_path, low_memory=False)

# 2. Filtrar nivel municipal (106 municipios: MUN > 0 y LOC == 0)
df_mun = df_clean[(df_clean["MUN"] > 0) & (df_clean["LOC"] == 0)][
    ["MUN", "NOM_MUN", "TVIVPARHAB", "VPH_INTER"]
].copy()

for col in ["TVIVPARHAB", "VPH_INTER"]:
    df_mun[col] = pd.to_numeric(df_mun[col], errors="coerce")

# 3. Calcular viviendas sin Internet y porcentaje sin Internet
df_mun["VPH_NO_INTER"] = df_mun["TVIVPARHAB"] - df_mun["VPH_INTER"]
df_mun["PCT_NO_INTER"] = (df_mun["VPH_NO_INTER"] / df_mun["TVIVPARHAB"]) * 100

# 4. Rankings Top 10 por mayor % sin Internet y por mayor volumen absoluto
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

# 5. Coincidencia entre ambos Top 10 y correlación (estilo DataUnderstanding_BasicStats.ipynb)
coincidencia = set(top10_pct["NOM_MUN"]).intersection(set(top10_abs["NOM_MUN"]))
correlacion = df_mun["PCT_NO_INTER"].corr(df_mun["VPH_NO_INTER"])

print("=== Top 10 Mayor % sin Internet ===")
print(top10_pct[["NOM_MUN", "TVIVPARHAB", "VPH_NO_INTER", "PCT_NO_INTER"]])

print("\n=== Top 10 Mayor Volumen sin Internet ===")
print(top10_abs[["NOM_MUN", "TVIVPARHAB", "VPH_NO_INTER", "PCT_NO_INTER"]])

print("\nMunicipios coincidentes en ambos Top 10:", coincidencia)
print("Cantidad de coincidentes:", len(coincidencia))
print(f"Correlación (PCT_NO_INTER vs VPH_NO_INTER): {correlacion:.4f}")

# 6. Exportar tabla comparativa a CSV en la carpeta donde se ejecuta el comando
df_resultado = pd.DataFrame({
    "Posicion": range(1, 11),
    "Mun_Mayor_Porcentaje": top10_pct["NOM_MUN"],
    "Pct_Sin_Internet": top10_pct["PCT_NO_INTER"].round(2),
    "Viv_Sin_Internet_Pct": top10_pct["VPH_NO_INTER"].astype(int),
    "Mun_Mayor_Volumen": top10_abs["NOM_MUN"],
    "Viv_Sin_Internet_Vol": top10_abs["VPH_NO_INTER"].astype(int),
    "Pct_Sin_Internet_Vol": top10_abs["PCT_NO_INTER"].round(2),
})

out_csv = Path.cwd() / "pregunta_6_resultado.csv"
df_resultado.to_csv(out_csv, index=False, encoding="utf-8-sig")

# 7. Generar y guardar gráfica comparativa en PNG 
fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

# Gráfica 1: Scatter plot (Proporción vs Volumen)
df_mun.plot(
    x="PCT_NO_INTER",
    y="VPH_NO_INTER",
    kind="scatter",
    ax=axes[0],
    color="#64748B",
    alpha=0.65,
    title=f"Proporción (%) vs. Cantidad sin Internet (r = {correlacion:.3f})"
)
axes[0].scatter(top10_pct["PCT_NO_INTER"], top10_pct["VPH_NO_INTER"], color="#C0392B", label="Top 10 Mayor %")
axes[0].scatter(top10_abs["PCT_NO_INTER"], top10_abs["VPH_NO_INTER"], color="#1F618D", label="Top 10 Mayor Volumen")
axes[0].set_xlabel("Porcentaje de Viviendas sin Internet (%)")
axes[0].set_ylabel("Viviendas sin Internet")
axes[0].legend()
axes[0].grid(True, linestyle="--", alpha=0.4)

# Gráfica 2: Barras horizontales Top 10 volumen sin Internet
top10_abs.sort_values("VPH_NO_INTER", ascending=True).plot(
    x="NOM_MUN",
    y="VPH_NO_INTER",
    kind="barh",
    ax=axes[1],
    color="#1F618D",
    legend=False,
    title="Top 10 Municipios con Mayor Volumen sin Internet"
)
axes[1].set_xlabel("Viviendas sin Internet")
axes[1].set_ylabel("")
axes[1].grid(True, axis="x", linestyle="--", alpha=0.4)

plt.tight_layout()
out_png = Path.cwd() / "pregunta_6_comparasion.png"
plt.savefig(out_png, dpi=300)
plt.close()

print(f"\nArchivos guardados:\n- {out_csv}\n- {out_png}")