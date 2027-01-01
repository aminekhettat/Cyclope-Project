set -eu
export PCB="$BS_SESSION_TMP/pcb182"
cp -r Couloir "$PCB"
python3 cpu.py projection python3 projection.py
for h in 0.16 0.11;do python3 cpu.py "182-V33-$h" python3 tension.py V33 "$h";done
