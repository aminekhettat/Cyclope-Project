set -eu
export PCB="$BS_SESSION_TMP/pcb"
cp -r ../227-sda/Liaisons "$PCB"
for fab in J P; do
 for item in USB5:0.04 GND:0.14; do
  python3 cpu.py "$fab-$item" python3 j1.py "$fab" "${item%:*}" "${item#*:}"
 done
done
