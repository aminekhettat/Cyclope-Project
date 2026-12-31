#!/bin/bash
set -eu
for src in ../90-fronts/KiCad/Protege ../21-humidite/KiCad/Limite/Touches ../100-rearmement/KiCad/Depart ../102-milieu/KiCad/Depart;do
 name=$(echo "$src"|cut -d/ -f2)
 kicad-cli sch erc --exit-code-violations -o "$name-erc.rpt" "$src.kicad_sch"
 kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o "$name-drc.rpt" "$src.kicad_pcb"
done
python3 interface.py >controle.txt
