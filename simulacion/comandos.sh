#!/bin/bash
# Taller L11, Parte 2. Comandos de todas las corridas.
# Ejecutar dentro del contenedor van3twin: bash comandos.sh
# Los CSV y los logs nuevos quedan en ~/results/Taller11/Repeticion
cd ~/VaN3Twin/ns-3-dev || exit 1
SALIDA=~/results/Taller11/Repeticion
if [ -e "$SALIDA" ]; then
  echo "Ya existe $SALIDA. Cambie el nombre para no mezclar corridas."; exit 1
fi
mkdir -p "$SALIDA"

M=src/automotive/examples/sumo_files_v2v_map
P=v2v-emergencyVehicleAlert

# datos N: flags comunes para N vehiculos
datos() {
  echo "--sumo-gui=false --met-sup=true --mob-trace=cars_$1.rou.xml --sumo-config=$M/map_$1.sumo.cfg"
}
# correr etiqueta "programa y flags"
correr() {
  echo ">>> $1"
  ./ns3 run --no-build "$2" > "$SALIDA/log_$1.txt" 2>&1
  grep -E "Average (PRR|latency)" "$SALIDA/log_$1.txt"
}
# Ruta de los CSV acumulados
C="--csv-log-cumulative=$SALIDA"

# Partes I y II: densidad
for N in 7 60; do
  correr "80211p_N$N" "$P-80211p $(datos $N) --sim-time=60 --tx-power=23 $C/dens_80211p"
  correr "ltev2x_N$N" "$P-ltev2x $(datos $N) --sim-time=60 --tx-power=23 $C/dens_ltev2x"
done

# Parte III: potencia de 10 dBm
correr 80211p_10dBm "$P-80211p $(datos 60) --sim-time=60 --tx-power=10 $C/barrido_80211p"
correr ltev2x_10dBm "$P-ltev2x $(datos 60) --sim-time=60 --tx-power=10 $C/barrido_ltev2x"

# Parte IV: periodo de reserva
correr ltev2x_pRsvp100 "$P-ltev2x $(datos 60) --sim-time=60 --tx-power=23 --pRsvp=100 $C/recursos_ltev2x"

# Parte V: dos vehiculos
correr ltev2x_N2 "$P-ltev2x $(datos 2) --sim-time=60 --tx-power=23 --penetrationRate=1"
correr ltev2x_N2_T2_20 "$P-ltev2x $(datos 2) --sim-time=60 --tx-power=23 --penetrationRate=1 --T2=20"

# Parte VI: NR-V2X
for N in 7 60; do
  correr "nrv2x_N$N" "$P-nrv2x $(datos $N) --simTime=60 --txPower=23 $C/dens_nrv2x"
done
correr nrv2x_10dBm "$P-nrv2x $(datos 60) --simTime=60 --txPower=10 $C/barrido_nrv2x"
correr nrv2x_1tx "$P-nrv2x $(datos 60) --simTime=60 --txPower=23 --slMaxTxTransNumPssch=1 $C/recursos_nrv2x"
correr nrv2x_mu0 "$P-nrv2x $(datos 60) --simTime=60 --txPower=23 --numerologyBwpSl=0 --t2=20 $C/recursos_nrv2x"
