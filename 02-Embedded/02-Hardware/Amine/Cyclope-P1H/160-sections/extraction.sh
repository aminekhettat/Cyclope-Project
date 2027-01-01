set -eu
python3 cpu.py audit python3 audit.py
export BOARD="$BS_SESSION_TMP/pcb/Cyclope.kicad_pcb"
cp -r Renfort "$BS_SESSION_TMP/pcb"
for h in 0.08 0.04 0.02;do
 H=$h python3 cpu.py "AL1-$h" python3 ../156-distribution/cuivre4.py "AL1-$h.csv" AL1
done
