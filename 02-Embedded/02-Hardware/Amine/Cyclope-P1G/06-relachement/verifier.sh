set -eu
python3 cuivre.py
kicad-cli pcb drc --all-track-errors --schematic-parity --exit-code-violations -o drc.rpt KiCad/Verrou.kicad_pcb
