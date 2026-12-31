set -eu
d=$(mktemp -d)
cp schema.py cuivre_initial.py verifier.py catalogue.csv "$d/"
(
 cd "$d"
 python3 schema.py
 python3 cuivre_initial.py
 kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o drc.rpt KiCad/Jauge.kicad_pcb
 python3 verifier.py >initial.txt
)
cp "$d/drc.rpt" initial-drc.rpt
cp "$d/initial.txt" initial.txt
