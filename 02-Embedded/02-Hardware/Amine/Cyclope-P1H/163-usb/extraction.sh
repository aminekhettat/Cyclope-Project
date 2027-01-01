set -eu
export PCB="$BS_SESSION_TMP/pcb"
cp -r Direct "$PCB"
for h in 0.20 0.14;do python3 cpu.py "163-GND-$h" python3 extraire.py GND "$h";done
for h in 0.16 0.11;do python3 cpu.py "163-V33-$h" python3 extraire.py V33 "$h";done
for rev in 161 163;do
 for h in 0.10 0.07;do python3 cpu.py "USB-$rev-$h" python3 diodes.py "$rev" "$h";done
done
