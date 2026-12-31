#!/bin/bash
set -eu
python3 generer.py
for a in Serie Double;do (
 cd "$a"
 python3 schema.py
 python3 cuivre.py
 kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o drc.rpt KiCad/Depart.kicad_pcb
 kicad-cli pcb render --width 1440 --height 1080 --quality basic -o Cuivre.png KiCad/Depart.kicad_pcb
 python3 ../verifier.py >controle.txt
);done
python3 bilan.py >bilan.txt
