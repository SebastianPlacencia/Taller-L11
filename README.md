# Taller L11, Parte 2: comparación de 802.11p, LTE-V2X y NR-V2X

Práctica de Redes Vehiculares y Heterogéneas (Universidad de Cuenca).
Autor: Sebastián Placencia.

Se ejecuta la misma aplicación, la alerta de vehículo de emergencia (EVA) de
VaN3Twin, sobre tres tecnologías de acceso radio, y se comparan el PRR y la
latencia media.

## Contenido

| Carpeta o archivo | Qué contiene |
|---|---|
| `results/` | Los ocho CSV de las corridas |
| `plot_rats.py` | Genera las tres gráficas a partir de `results/` |
| `imagenes/` | Gráficas y diagramas del informe |
| `simulacion/comandos.sh` | Comandos de todas las corridas, por partes |
| `simulacion/logs/` | Salida de consola de las últimas corridas |
| `simulacion/parte5/` | CSV de la corrida con 2 vehículos |

## Archivos de `results/`

Todos tienen las columnas `current_txpower_dBm,avg_PRR,avg_latency_ms`. Las
corridas simulan 60 s.

| Archivo | Parte | Filas, en orden |
|---|---|---|
| `dens_80211p.csv`, `dens_ltev2x.csv` | I y II | 7 y 60 vehículos, 23 dBm |
| `dens_nrv2x.csv` | VI | 7 y 60 vehículos, 23 dBm |
| `barrido_80211p.csv`, `barrido_ltev2x.csv` | III | 60 vehículos, 10 dBm |
| `barrido_nrv2x.csv` | VI | 60 vehículos, 10 dBm |
| `recursos_ltev2x.csv` | IV | `pRsvp = 100 ms` |
| `recursos_nrv2x.csv` | VI | 1 transmisión; después `mu = 0` con `t2 = 20` |

La Parte V (2 vehículos) no usa CSV acumulado. Dio un PRR de 0.972973 y una
latencia de 73.7858 ms. Con `--T2=20` dio 0.989189 y 81.4243 ms.

## Generar las gráficas

```bash
pip install pandas matplotlib
python3 plot_rats.py
```

## Repetir las simulaciones

`simulacion/comandos.sh` se ejecuta dentro del contenedor `van3twin`. Las
corridas de LTE-V2X y NR-V2X con 60 vehículos tardaron entre 10 y 21 minutos
cada una.

Con `mu = 0` hay que usar `--t2=20`. Con el valor por defecto (81) la ventana de
selección dura más que el periodo de reserva y el simulador se detiene.
