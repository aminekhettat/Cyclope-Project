set -eu
python3 cpu.py masse python3 masse.py
export PCB="$BS_SESSION_TMP/pcb"
cp -r Bord "$PCB"
for spec in 'GND 0.20' 'GND 0.14' 'V33 0.16' 'V33 0.11' 'DOVDD 0.08' 'DOVDD 0.04';do
 set -- $spec
 python3 cpu.py "161-$1-$2" python3 extraire.py "$@"
done
for h in 0.08 0.04 0.02;do
 H=$h BOARD="$PCB/Cyclope.kicad_pcb" python3 cpu.py "AL1-$h" python3 ../156-distribution/cuivre4.py "AL1-$h.csv" AL1 VRTC CHGLED
done
