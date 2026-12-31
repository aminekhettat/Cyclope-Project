set -eu
python3 variante.py
p=KiCad/Double/Principal
kicad-cli sch erc --exit-code-violations -o Double-erc.rpt "$p.kicad_sch"
kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o Double-drc.rpt "$p.kicad_pcb"
