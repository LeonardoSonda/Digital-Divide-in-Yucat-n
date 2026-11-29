"""
Pregunta 1: ¿Cómo cambia la priorización de los municipios dependiendo de si el
criterio es la proporción de viviendas sin acceso o el número de viviendas afectadas?

Acceso = viviendas particulares habitadas con internet (VPH_INTER, Censo 2020).
Sin acceso = TVIVPARHAB - VPH_INTER.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Si no encuentra el archivo solo, pon aquí la ruta completa del .csv
CSV_PATH = None
NOMBRE_CSV = "conjunto_de_datos_ageb_urbana_31_cpv2020.csv"
TOP_N = 10


def encontrar_csv():
    if CSV_PATH:
        return Path(CSV_PATH)
    inicio = Path(__file__).resolve().parent
    for base in (inicio, *inicio.parents):
        encontrados = list(base.glob(f"**/{NOMBRE_CSV}"))
        if encontrados:
            return encontrados[0]
    raise FileNotFoundError(f"No se encontró {NOMBRE_CSV}; define CSV_PATH.")


def cargar_municipios(ruta):
    """Una fila por municipio (renglón 'Total del municipio' del INEGI)."""
    try:
        df = pd.read_csv(ruta, dtype=str, na_values=["*", "N/D"], encoding="utf-8")
    except UnicodeDecodeError:
        df = pd.read_csv(ruta, dtype=str, na_values=["*", "N/D"], encoding="latin-1")
    df.columns = df.columns.str.strip().str.upper()

    # En el archivo del INEGI: MUN != 000 y LOC == 0000 => total del municipio
    mun = df[(df["MUN"] != "000") & (df["LOC"] == "0000")].copy()
    if mun.empty:  # respaldo: sumar manzanas
        manz = df[(df["MUN"] != "000") & (df["MZA"] != "000")].copy()
        for c in ["TVIVPARHAB", "VPH_INTER"]:
            manz[c] = pd.to_numeric(manz[c], errors="coerce")
        mun = manz.groupby(["MUN", "NOM_MUN"], as_index=False)[["TVIVPARHAB", "VPH_INTER"]].sum()

    for c in ["TVIVPARHAB", "VPH_INTER"]:
        mun[c] = pd.to_numeric(mun[c], errors="coerce")
    return mun[["MUN", "NOM_MUN", "TVIVPARHAB", "VPH_INTER"]].dropna().reset_index(drop=True)


def main():
    df = cargar_municipios(encontrar_csv())
    df = df.rename(columns={"NOM_MUN": "municipio", "TVIVPARHAB": "viviendas", "VPH_INTER": "con_internet"})

    df["sin_internet"] = df["viviendas"] - df["con_internet"]
    df["prop_sin_%"] = df["sin_internet"] / df["viviendas"] * 100

    # Ranking 1 = mayor prioridad
    df["rank_prop"] = df["prop_sin_%"].rank(ascending=False, method="min").astype(int)
    df["rank_abs"] = df["sin_internet"].rank(ascending=False, method="min").astype(int)
    df["cambio_rank"] = df["rank_prop"] - df["rank_abs"]  # >0: sube al usar el número absoluto

    # Spearman = correlación de Pearson entre rankings
    spearman = df["rank_prop"].corr(df["rank_abs"])
    top_prop = set(df.nsmallest(TOP_N, "rank_prop")["municipio"])
    top_abs = set(df.nsmallest(TOP_N, "rank_abs")["municipio"])

    cols = ["municipio", "viviendas", "sin_internet", "prop_sin_%", "rank_prop", "rank_abs", "cambio_rank"]
    print(f"\nMunicipios analizados: {len(df)}")
    print(f"Correlación de Spearman entre ambos rankings: {spearman:.3f}")
    print(f"Coincidencia en el Top {TOP_N}: {len(top_prop & top_abs)} de {TOP_N}")

    print(f"\n=== Top {TOP_N} por PROPORCIÓN de viviendas sin internet ===")
    print(df.nsmallest(TOP_N, "rank_prop")[cols].round(1).to_string(index=False))
    print(f"\n=== Top {TOP_N} por NÚMERO de viviendas sin internet ===")
    print(df.nsmallest(TOP_N, "rank_abs")[cols].round(1).to_string(index=False))

    print(f"\nSolo en Top {TOP_N} por proporción: {sorted(top_prop - top_abs)}")
    print(f"Solo en Top {TOP_N} por número:     {sorted(top_abs - top_prop)}")

    df.sort_values("rank_prop")[cols].to_csv("pregunta_1_resultado.csv", index=False, encoding="utf-8-sig")

    # ---- Gráficas ----
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

    # (a) proporción vs número, destacando los Top N de cada criterio
    ax1.scatter(df["prop_sin_%"], df["sin_internet"], c="lightgray", edgecolor="gray")
    for nombre, conjunto, color in [("Top proporción", top_prop, "tab:red"), ("Top número", top_abs, "tab:blue")]:
        sub = df[df["municipio"].isin(conjunto)]
        ax1.scatter(sub["prop_sin_%"], sub["sin_internet"], c=color, label=nombre, edgecolor="black")
        for _, r in sub.iterrows():
            ax1.annotate(r["municipio"], (r["prop_sin_%"], r["sin_internet"]), fontsize=7, xytext=(3, 3),
                         textcoords="offset points")
    ax1.set_xlabel("% de viviendas sin internet")
    ax1.set_ylabel("Viviendas sin internet (número)")
    ax1.set_title("Proporción vs. número de viviendas afectadas")
    ax1.legend()

    # (b) cómo cambia la posición de cada municipio entre criterios
    union = df[df["municipio"].isin(top_prop | top_abs)]
    for _, r in union.iterrows():
        color = "tab:green" if r["cambio_rank"] > 0 else "tab:red" if r["cambio_rank"] < 0 else "gray"
        ax2.plot([0, 1], [r["rank_prop"], r["rank_abs"]], marker="o", color=color)
        ax2.text(-0.03, r["rank_prop"], r["municipio"], ha="right", va="center", fontsize=8)
        ax2.text(1.03, r["rank_abs"], r["municipio"], ha="left", va="center", fontsize=8)
    ax2.set_xticks([0, 1])
    ax2.set_xticklabels(["Ranking por\nproporción", "Ranking por\nnúmero"])
    ax2.set_xlim(-0.6, 1.6)
    ax2.invert_yaxis()
    ax2.set_ylabel("Posición (1 = mayor prioridad)")
    ax2.set_title("Cambio de prioridad según el criterio (verde = sube)")

    plt.tight_layout()
    plt.savefig("pregunta_1_priorizacion.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()