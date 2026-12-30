set -eu
python3 carte.py
kicad-cli pcb drc --all-track-errors --schematic-parity --exit-code-violations -o drc.rpt KiCad/Touches.kicad_pcb
