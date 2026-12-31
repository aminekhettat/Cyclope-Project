set -eu
d=$1
python3 preparer.py "$d"
cp liaisons.txt "$d/ajouts"
: >"$d/fixe"
python3 ../38-dvp/poser.py "$d"
kicad-cli sch erc --exit-code-violations -o "$d/erc.rpt" "$d/KiCad/Principal.kicad_sch"
kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o "$d/drc.rpt" "$d/KiCad/Principal.kicad_pcb"
