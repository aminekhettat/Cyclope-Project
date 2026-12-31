#!/bin/bash
set -eu
d=$(mktemp -d)
for f in ../72-reset/KiCad/Marge/Principal ../73-veille/KiCad/Veille; do
 n=${f##*/}
 kicad-cli sch erc --exit-code-violations -o "$n-erc.rpt" "$f.kicad_sch"
 kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o "$n-drc.rpt" "$f.kicad_pcb"
 kicad-cli sch export netlist --format kicadxml -o "$d/$n.xml" "$f.kicad_sch"
done
python3 verifier.py "$d"
