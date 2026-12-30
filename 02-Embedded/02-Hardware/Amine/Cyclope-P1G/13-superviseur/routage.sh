set -eu
python3 schema.py
python3 router.py
kicad-cli pcb drc --all-track-errors --schematic-parity --exit-code-violations -o drc.rpt KiCad/Protege/Protege.kicad_pcb
