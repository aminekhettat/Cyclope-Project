set -eu
export PCB="$BS_SESSION_TMP/pcb"
cp -r ../227-sda/Liaisons "$PCB"
for p in J P; do
 for item in V33:0.11 GND:0.14 V33:0.16 GND:0.20; do
  net=${item%:*}
  h=${item#*:}
  if [ ! -s "$p-$net-$h-Tubes.csv" ];then python3 cpu.py "$p-$item" python3 ports.py "$p" "$net" "$h"; fi
 done
done
