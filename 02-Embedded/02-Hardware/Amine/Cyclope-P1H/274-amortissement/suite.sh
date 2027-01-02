set -eu
for CARTE in H227 V1; do
 export CARTE
 export PCB="$BS_SESSION_TMP/$CARTE"
 if [ "$CARTE" = H227 ]; then cp -r ../227-sda/Liaisons "$PCB"; else cp -r ../245-cem/V1 "$PCB"; fi
done
for item in VSYS:0.04 GND:0.14 VSYS:0.08 GND:0.20; do
 for CARTE in H227 V1; do
  export CARTE
  export PCB="$BS_SESSION_TMP/$CARTE"
  net=${item%:*}
  h=${item#*:}
  if [ ! -s "$CARTE-J-$net-$h-Z.csv" ];then python3 cpu.py "$CARTE-J-$item" python3 ports.py J "$net" "$h"; fi
 done
done
