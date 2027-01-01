set -eu
mkdir -p "$TMPDIR/h121pcb/r"
d="$TMPDIR/h121pcb"
python3 -B carte.py
bash check.sh
cp drc.rpt placement.rpt
cp KiCad/Cyclope.kicad_pcb "$d/placed"
g++ -O3 -std=c++20 route.cpp -o "$d/strict"
python3 -B grille.py > "$d/r/grid"
(cd "$d/r";../strict 1 <grid)
cp "$d/r/routes.txt" pistes.txt
python3 -B ajuster.py
python3 -B cuivre.py
python3 -B marquage.py
bash check.sh
python3 -B bilan.py
