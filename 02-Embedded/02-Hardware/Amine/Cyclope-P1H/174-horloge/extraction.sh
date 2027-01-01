set -eu
export PCB="$BS_SESSION_TMP/pcb"
cp -r ../164-diodes/Renfort "$PCB"
for h in 0.20 0.14; do
 if [ ! -f "174-GND-$h.csv" ];then python3 cpu.py "174-GND-$h" python3 extraire.py GND "$h";fi
done
