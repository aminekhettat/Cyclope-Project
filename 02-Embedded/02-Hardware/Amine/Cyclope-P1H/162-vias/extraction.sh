set -eu
export PCB="$BS_SESSION_TMP/pcb"
cp -r Detour "$PCB"
for h in 0.20 0.14;do python3 cpu.py "162-GND-$h" python3 extraire.py GND "$h";done
for rev in 161 162;do
 for h in 0.08 0.04;do python3 cpu.py "CLR-$rev-$h" python3 signal_clr.py "$rev" "$h";done
done
