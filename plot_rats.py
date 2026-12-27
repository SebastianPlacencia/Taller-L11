# plot_rats.py - Taller L11, Parte 2
# Uso: python3 plot_rats.py   (junto a la carpeta results/ con los ocho CSV)
# Basado en el script de la guia. Cambios: estilo, nombres de salida y
# etiqueta del punto mu=0, que necesito --t2=20.
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

R = "results/"
SALIDA = "imagenes/"
APELLIDO = "placencia"
RATS = {  # clave: (nombre, color, marcador, trazo)
    "80211p": ("802.11p", "#0072B2", "o", "-"),
    "ltev2x": ("LTE-V2X", "#D55E00", "s", "--"),
    "nrv2x": ("NR-V2X", "#009E73", "^", "-."),
}
plt.rcParams.update({
    "font.size": 9, "axes.labelsize": 9, "xtick.labelsize": 8,
    "ytick.labelsize": 8, "legend.fontsize": 8, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.color": "#DDDDDD",
    "grid.linewidth": 0.6, "axes.axisbelow": True, "legend.frameon": False,
})


def leer(nombre):
    ruta = R + nombre
    return pd.read_csv(ruta) if os.path.exists(ruta) else None


def ref60(k):  # fila de N = 60 vehiculos a 23 dBm
    df = leer(f"dens_{k}.csv")
    return None if df is None or len(df) < 2 else df.iloc[[1]]


def dos_paneles(series, etiqueta_x, marcas_x, archivo):
    fig, ax = plt.subplots(1, 2, figsize=(7.0, 2.6))
    for k, (x, df) in series.items():
        nombre, color, m, ls = RATS[k]
        est = dict(color=color, marker=m, ls=ls, lw=1.6, ms=6, label=nombre)
        ax[0].plot(x, df.avg_PRR, **est)
        ax[1].plot(x, df.avg_latency_ms, **est)
    ax[0].set_ylim(0, 1.05)
    ax[0].set_ylabel("PRR medio")
    ax[1].set_yscale("log")
    ax[1].set_ylim(0.1, 40)
    ax[1].set_yticks([0.1, 0.2, 0.5, 1, 2, 5, 10, 20])
    ax[1].set_yticklabels(["0.1", "0.2", "0.5", "1", "2", "5", "10", "20"])
    ax[1].minorticks_off()
    ax[1].set_ylabel("Latencia media [ms]")
    for a in ax:
        a.set_xlabel(etiqueta_x)
        a.set_xticks(marcas_x)
        a.margins(x=0.08)
    h, l = ax[0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=3)
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    fig.savefig(f"{SALIDA}L11P2_{archivo}_{APELLIDO}.png", dpi=300)
    plt.close(fig)


os.makedirs(SALIDA, exist_ok=True)

# Grafica 1: densidad (filas en orden N = 7, 60)
s = {}
for k in RATS:
    df = leer(f"dens_{k}.csv")
    if df is not None:
        s[k] = ([7, 60][:len(df)], df)
dos_paneles(s, "Número de vehículos", [7, 60], "densidad")

# Grafica 2: potencia (N = 60); une 10 dBm con el punto de 23 dBm
s = {}
for k in RATS:
    partes = [p for p in (leer(f"barrido_{k}.csv"), ref60(k)) if p is not None]
    if partes:
        df = pd.concat(partes).sort_values("current_txpower_dBm")
        s[k] = (df.current_txpower_dBm, df)
dos_paneles(s, "Potencia de transmisión [dBm]", [10, 23], "potencia")

# Grafica 3: recursos (N = 60, 23 dBm)
ETQ = {
    "ltev2x": [("referencia", (-7, 7), "right"), ("pRsvp = 100", (-8, -3), "right")],
    "nrv2x": [("referencia", (-8, -3), "right"), ("1 transmisión", (0, -14), "center"),
              ("µ = 0, t2 = 20", (8, 6), "left")],
}
fig, ax = plt.subplots(figsize=(3.45, 2.8))
for k, etiquetas in ETQ.items():
    partes = [p for p in (ref60(k), leer(f"recursos_{k}.csv")) if p is not None]
    if not partes:
        continue
    df = pd.concat(partes)
    nombre, color, m, _ = RATS[k]
    ax.scatter(df.avg_PRR, df.avg_latency_ms, color=color, marker=m, s=38,
               label=nombre, zorder=3)
    for x, y, (t, d, ha) in zip(df.avg_PRR, df.avg_latency_ms, etiquetas):
        ax.annotate(t, (x, y), textcoords="offset points", xytext=d, ha=ha,
                    fontsize=8)
ax.set_xlim(0.93, 1.0)
ax.set_ylim(0, 60)
ax.set_xlabel("PRR medio")
ax.set_ylabel("Latencia media [ms]")
fig.legend(loc="upper center", ncol=2)
fig.tight_layout(rect=(0, 0, 1, 0.93))
fig.savefig(f"{SALIDA}L11P2_recursos_{APELLIDO}.png", dpi=300)
