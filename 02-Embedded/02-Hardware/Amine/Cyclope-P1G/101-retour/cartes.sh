#!/bin/bash
set -eu
for src in ../90-fronts/KiCad/Marge/Principal ../90-fronts/KiCad/Protege ../100-rearmement/KiCad/Depart;do
 name=$(basename "$src")
 kicad-cli sch erc --exit-code-violations -o "$name-erc.rpt" "$src.kicad_sch"
 kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o "$name-drc.rpt" "$src.kicad_pcb"
done
python3 interface.py >controle.txt
