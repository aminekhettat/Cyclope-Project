set -eu
python3 router.py
kicad-cli pcb drc --schematic-parity --all-track-errors --exit-code-violations -o drc.rpt KiCad/Protege.kicad_pcb
