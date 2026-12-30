set -eu
carte=../07-usb/KiCad/P1A
kicad-cli sch erc -o erc.rpt "$carte.kicad_sch"
kicad-cli pcb drc --all-track-errors --schematic-parity --exit-code-violations -o drc.rpt "$carte.kicad_pcb"
python3 budget.py
