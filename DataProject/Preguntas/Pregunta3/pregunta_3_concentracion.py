"""
Pregunta 3: ¿Qué municipios concentran el mayor número de viviendas sin acceso a internet?

Fuente: INEGI, Censo de Población y Vivienda 2020, resultados por AGEB y manzana urbana (Yucatán).
Nivel de análisis: renglones "Total del municipio" (MUN != 000 y LOC == 0000), 106 municipios.

Definiciones (mismas que el resto del equipo):
    TVIVPARHAB  = total de viviendas particulares habitadas
    VPH_INTER   = viviendas particulares habitadas que disponen de internet
    sin_internet = TVIVPARHAB - VPH_INTER                      (unidad: viviendas)
    pct_del_estado = sin_internet_mun / sin_internet_estatal * 100   (unidad: %)
    pct_acumulado  = suma acumulada de pct_del_estado, de mayor a menor

Comprobación de robustez: se repite el cálculo con VIVPARH_CV (viviendas particulares
habitadas con características), que es el universo con el que el INEGI levanta VPH_INTER.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Si no encuentra el archivo solo, pon aquí la ruta completa del .csv
CSV_PATH = None
NOMBRES_CSV = ["conjunto_de_datos_ageb_urbana_31_cpv2020.csv", "db_2020.csv"]
TOP_N = 10
COLUMNAS = ["TVIVPARHAB", "VIVPARH_CV", "VPH_INTER"]


def encontrar_csv():
    if CSV_PATH:
        return Path(CSV_PATH)
    inicio = Path(__file__).resolve().parent
    for nombre in NOMBRES_CSV:
        for base in (inicio, *inicio.parents):
            encontrados = list(base.glob(f"**/{nombre}"))
            if encontrados:
                return encontrados[0]
    raise FileNotFoundError(f"No se encontró ninguno de {NOMBRES_CSV}; define CSV_PATH.")


def cargar(ruta):
    """Devuelve (renglón estatal, tabla municipal) con las columnas numéricas."""
    try:
        df = pd.read_csv(ruta, dtype=str, na_values=["*", "N/D"], encoding="utf-8")
    except UnicodeDecodeError:
        df = pd.read_csv(ruta, dtype=str, na_values=["*", "N/D"], encoding="latin-1")
    df.columns = df.columns.str.strip().str.upper()

    # Los códigos vienen con ceros a la izquierda ("000", "0000"); se comparan como número
    # para que funcione igual con el archivo original y con el limpio.
    mun_cod = pd.to_numeric(df["MUN"], errors="coerce")
    loc_cod = pd.to_numeric(df["LOC"], errors="coerce")

    estado = df[mun_cod == 0].iloc[0]
    mun = df[(mun_cod != 0) & (loc_cod == 0)].copy()
    for c in COLUMNAS:
        mun[c] = pd.to_numeric(mun[c], errors="coerce")
    return estado, mun[["MUN", "NOM_MUN", *COLUMNAS]].reset_index(drop=True)


def ranking(mun, denominador):
    t = mun[["MUN", "NOM_MUN", denominador, "VPH_INTER"]].rename(
        columns={"NOM_MUN": "municipio", denominador: "viviendas", "VPH_INTER": "con_internet"}
    )
    t["sin_internet"] = t["viviendas"] - t["con_internet"]
    t["pct_sin_internet"] = t["sin_internet"] / t["viviendas"] * 100
    t = t.sort_values("sin_internet", ascending=False).reset_index(drop=True)
    t["lugar"] = t.index + 1
    t["pct_del_estado"] = t["sin_internet"] / t["sin_internet"].sum() * 100
    t["pct_acumulado"] = t["pct_del_estado"].cumsum()
    return t


def main():
    ruta = encontrar_csv()
    estado, mun = cargar(ruta)
    print(f"Archivo: {ruta}")

    # ---------- Calidad de los datos usados ----------
    print("\n=== Comprobaciones ===")
    print("Municipios:", len(mun))
    print("Valores faltantes en las columnas usadas:", int(mun[COLUMNAS].isna().sum().sum()))
    for c in COLUMNAS:
        suma = int(mun[c].sum())
        total = int(float(estado[c]))
        print(f"{c}: suma municipal = {suma:,} | total estatal = {total:,} | coincide: {suma == total}")
    print("Municipios con más viviendas con internet que viviendas (inconsistencia):",
          int((mun["VPH_INTER"] > mun["TVIVPARHAB"]).sum()))

    # ---------- Respuesta ----------
    t = ranking(mun, "TVIVPARHAB")
    total_sin = int(t["sin_internet"].sum())
    print(f"\nViviendas sin internet en Yucatán: {total_sin:,}")

    top = t.head(TOP_N)
    print(f"\n=== Top {TOP_N}: municipios con más viviendas sin internet ===")
    print(top[["lugar", "municipio", "viviendas", "sin_internet", "pct_sin_internet",
               "pct_del_estado", "pct_acumulado"]].round(1).to_string(index=False))

    n50 = int((t["pct_acumulado"] < 50).sum() + 1)
    n80 = int((t["pct_acumulado"] < 80).sum() + 1)
    merida = t.iloc[0]
    print(f"\nMunicipios necesarios para reunir el 50% de las viviendas sin internet: {n50} de {len(t)}")
    print(f"Municipios necesarios para reunir el 80%: {n80} de {len(t)}")
    print(f"El top {TOP_N} reúne el {top['pct_acumulado'].iloc[-1]:.1f}% del total estatal.")
    print(f"{merida['municipio']} sola concentra el {merida['pct_del_estado']:.1f}% "
          f"aunque su porcentaje sin internet ({merida['pct_sin_internet']:.1f}%) es el "
          f"{int(t['pct_sin_internet'].rank(ascending=False, method='min')[0])}° de {len(t)}.")

    # ---------- Robustez: mismo cálculo con VIVPARH_CV ----------
    t_cv = ranking(mun, "VIVPARH_CV")
    mismo = list(t_cv.head(TOP_N)["municipio"]) == list(top["municipio"])
    print(f"\nCon VIVPARH_CV como denominador el top {TOP_N} sale igual y en el mismo orden: {mismo}")

    # ---------- Salidas ----------
    t.round(2).to_csv("pregunta_3_resultado.csv", index=False, encoding="utf-8-sig")

    n_graf = 15
    g = t.head(n_graf)
    fig, ax = plt.subplots(figsize=(11, 6), dpi=150)
    colores = ["#2e6f9e" if i < TOP_N else "#9fb7cc" for i in range(n_graf)]
    ax.bar(g["municipio"], g["sin_internet"], color=colores)
    for x, (v, p) in enumerate(zip(g["sin_internet"], g["pct_del_estado"])):
        ax.text(x, v + total_sin * 0.004, f"{v:,.0f}\n{p:.1f}%", ha="center", va="bottom", fontsize=7.5)
    ax.set_ylabel("Viviendas sin internet (número de viviendas)")
    ax.set_xlabel("Municipio")
    ax.tick_params(axis="x", rotation=45)
    plt.setp(ax.get_xticklabels(), ha="right")
    ax.set_ylim(0, g["sin_internet"].max() * 1.15)

    ax2 = ax.twinx()
    ax2.plot(g["municipio"], g["pct_acumulado"], color="#d1495b", marker="o", linewidth=2)
    ax2.axhline(50, color="#d1495b", linestyle="--", linewidth=1, alpha=0.6)
    ax2.text(n_graf - 0.5, 51, "50% del total estatal", color="#d1495b", ha="right", fontsize=8)
    ax2.set_ylim(0, 100)
    ax2.set_ylabel("% acumulado del total estatal de viviendas sin internet", color="#d1495b")

    ax.set_title(f"Yucatán 2020: {top['pct_acumulado'].iloc[-1]:.1f}% de las viviendas sin internet "
                 f"está en {TOP_N} de los {len(t)} municipios\n"
                 f"Los {n_graf} municipios con más viviendas sin internet (barras) y % acumulado (línea)")
    fig.text(0.01, 0.01, "Fuente: INEGI, Censo de Población y Vivienda 2020, resultados por AGEB y manzana urbana. "
             "Sin internet = TVIVPARHAB − VPH_INTER.", fontsize=7, color="#555")
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig("pregunta_3_concentracion.png")
    print("\nArchivos generados: pregunta_3_resultado.csv, pregunta_3_concentracion.png")


if __name__ == "__main__":
    main()
