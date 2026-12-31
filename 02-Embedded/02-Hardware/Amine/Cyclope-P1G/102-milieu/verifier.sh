#!/bin/bash
set -eu
python3 schema.py
python3 cuivre.py
kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o drc.rpt KiCad/Depart.kicad_pcb
python3 verifier.py >controle.txt
python3 bilan.py >bilan.txt
python3 comparer.py
