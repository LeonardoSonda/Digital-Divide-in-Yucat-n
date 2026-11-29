"""
Pregunta 2: ¿Qué limitaciones surgen al utilizar datos de 2020 para tomar una decisión actual?

Se cuantifican las limitaciones con los propios datos:
  1. Antigüedad del dato y cobertura (solo zonas urbanas, datos confidenciales '*').
  2. La variable 'internet en la vivienda' no captura todo el acceso (celular, calidad).
  3. Sensibilidad: si la brecha cambió desde 2020 de forma distinta en cada municipio,
     ¿cuánto se mueve la priorización? (simulación hipotética, NO es una estimación real)
"""
from datetime import date
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

CSV_PATH = None  # ruta completa del .csv si no lo encuentra solo
NOMBRE_CSV = "conjunto_de_datos_ageb_urbana_31_cpv2020.csv"
TOP_N = 10
N_SIM = 2000
RNG = np.random.default_rng(42)

# Supuestos hipotéticos de cambio 2020 -> hoy (por municipio, al azar)
CIERRE_BRECHA = (0.20, 0.70)   # fracción de la brecha (proporción sin internet) que se cierra
CRECIM_VIVIENDAS = (0.00, 0.20)  # crecimiento del total de viviendas


def encontrar_csv():
    if CSV_PATH:
        return Path(CSV_PATH)
    inicio = Path(__file__).resolve().parent
    for base in (inicio, *inicio.parents):
        encontrados = list(base.glob(f"**/{NOMBRE_CSV}"))
        if encontrados:
            return encontrados[0]
    raise FileNotFoundError(f"No se encontró {NOMBRE_CSV}; define CSV_PATH.")


def leer(ruta):
    try:
        df = pd.read_csv(ruta, dtype=str, na_values=["*", "N/D"], encoding="utf-8")
    except UnicodeDecodeError:
        df = pd.read_csv(ruta, dtype=str, na_values=["*", "N/D"], encoding="latin-1")
    df.columns = df.columns.str.strip().str.upper()
    return df


def a_num(df, cols):
    for c in cols:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")
    return df


def ranking(matriz):
    """Rankings por fila (1 = valor más alto)."""
    return (-matriz).argsort(axis=-1).argsort(axis=-1) + 1


def main():
    df = leer(encontrar_csv())
    cols = ["TVIVPARHAB", "VPH_INTER", "VPH_CEL"]
    df = a_num(df, cols)

    # ---------- 1. Antigüedad y cobertura ----------
    manz = df[(df["MUN"] != "000") & (df["MZA"] != "000")]
    mun = df[(df["MUN"] != "000") & (df["LOC"] == "0000")].dropna(subset=["TVIVPARHAB", "VPH_INTER"]).copy()

    print("=== 1. ANTIGÜEDAD Y COBERTURA ===")
    print(f"Levantamiento del Censo: marzo 2020 -> antigüedad de ~{date.today().year - 2020} años")
    print(f"Municipios con datos: {len(mun)} | Manzanas urbanas: {len(manz)}")
    sup = manz["VPH_INTER"].isna().mean() * 100
    print(f"Manzanas con dato de internet confidencial/no disponible ('*'): {sup:.1f}%")
    print("Cobertura: el archivo es solo ámbito URBANO; las localidades rurales no están incluidas.")

    # ---------- 2. Alcance de la variable ----------
    if "VPH_CEL" in df.columns:
        t = mun[["TVIVPARHAB", "VPH_INTER", "VPH_CEL"]].sum()
        print("\n=== 2. ALCANCE DE LA VARIABLE 'INTERNET EN LA VIVIENDA' ===")
        print(f"Viviendas con internet:  {t['VPH_INTER'] / t['TVIVPARHAB'] * 100:.1f}%")
        print(f"Viviendas con celular:   {t['VPH_CEL'] / t['TVIVPARHAB'] * 100:.1f}%")
        print("El censo no mide velocidad, calidad, costo ni uso real; solo si hay internet en la vivienda.")

    # ---------- 3. Sensibilidad de la priorización ----------
    mun["sin"] = mun["TVIVPARHAB"] - mun["VPH_INTER"]
    mun["prop"] = mun["sin"] / mun["TVIVPARHAB"]
    n = len(mun)

    prop0, viv0 = mun["prop"].to_numpy(), mun["TVIVPARHAB"].to_numpy()
    abs0 = mun["sin"].to_numpy()

    cierre = RNG.uniform(*CIERRE_BRECHA, size=(N_SIM, n))
    crec = RNG.uniform(*CRECIM_VIVIENDAS, size=(N_SIM, n))
    prop_sim = prop0 * (1 - cierre)
    abs_sim = viv0 * (1 + crec) * prop_sim

    r0 = {"prop": ranking(prop0), "abs": ranking(abs0)}
    rs = {"prop": ranking(prop_sim), "abs": ranking(abs_sim)}

    resultados, retencion, corr = {}, {}, {}
    for k in ["prop", "abs"]:
        top0 = r0[k] <= TOP_N
        retencion[k] = (rs[k] <= TOP_N)[:, :].mean(axis=0)            # prob. de estar en Top N
        resultados[k] = ((rs[k] <= TOP_N) & top0).sum(axis=1)          # cuántos del Top N 2020 se conservan
        a, b = r0[k] - r0[k].mean(), rs[k] - rs[k].mean(axis=1, keepdims=True)
        corr[k] = (b * a).sum(axis=1) / np.sqrt((b ** 2).sum(axis=1) * (a ** 2).sum())

    nombres = {"prop": "Proporción", "abs": "Número"}
    print("\n=== 3. SENSIBILIDAD DE LA PRIORIZACIÓN (simulación hipotética) ===")
    print(f"Supuestos: cierre de brecha {CIERRE_BRECHA}, crecimiento de viviendas {CRECIM_VIVIENDAS}, {N_SIM} simulaciones")
    for k in ["prop", "abs"]:
        print(f"\nCriterio: {nombres[k]}")
        print(f"  Spearman medio vs. ranking 2020: {corr[k].mean():.3f} (mínimo {corr[k].min():.3f})")
        print(f"  Del Top {TOP_N} de 2020 se conservan en promedio: {resultados[k].mean():.1f} de {TOP_N}")

    tabla = pd.DataFrame({
        "municipio": mun["NOM_MUN"].to_numpy(),
        "rank_2020_prop": r0["prop"], "prob_top_prop_%": retencion["prop"] * 100,
        "rank_2020_abs": r0["abs"], "prob_top_abs_%": retencion["abs"] * 100,
    })
    top_union = tabla[(tabla["rank_2020_prop"] <= TOP_N) | (tabla["rank_2020_abs"] <= TOP_N)]
    print(f"\nProbabilidad de seguir en el Top {TOP_N} (municipios del Top {TOP_N} de 2020 en cualquier criterio):")
    print(top_union.sort_values("rank_2020_prop").round(1).to_string(index=False))
    tabla.sort_values("rank_2020_prop").to_csv("pregunta_2_sensibilidad.csv", index=False, encoding="utf-8-sig")

    # ---------- Gráficas ----------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6), gridspec_kw={"width_ratios": [2, 1]})

    u = top_union.sort_values("rank_2020_prop")
    y = np.arange(len(u))
    ax1.barh(y - 0.2, u["prob_top_prop_%"], height=0.4, label="Criterio: proporción", color="tab:red")
    ax1.barh(y + 0.2, u["prob_top_abs_%"], height=0.4, label="Criterio: número", color="tab:blue")
    ax1.set_yticks(y)
    ax1.set_yticklabels(u["municipio"])
    ax1.invert_yaxis()
    ax1.set_xlabel(f"% de simulaciones en que sigue en el Top {TOP_N}")
    ax1.set_title("Estabilidad de la priorización si la brecha cambió desde 2020")
    ax1.legend()

    ax2.boxplot([corr["prop"], corr["abs"]])
    ax2.set_xticklabels(["Proporción", "Número"])
    ax2.set_ylabel("Correlación de Spearman con el ranking 2020")
    ax2.set_title("Cuánto cambia el ranking completo")

    plt.tight_layout()
    plt.savefig("pregunta_2_limitaciones_2020.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()