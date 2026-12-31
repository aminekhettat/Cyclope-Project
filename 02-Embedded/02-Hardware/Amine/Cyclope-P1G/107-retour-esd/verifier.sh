set -eu
python3 variante.py
src=KiCad/Retour/Principal
kicad-cli sch erc --exit-code-violations -o erc.rpt "$src.kicad_sch"
kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o drc.rpt "$src.kicad_pcb"
python3 controle.py >controle.txt
python3 vue.py
python3 surface.py
python3 banc.py
python3 bilan.py >bilan.txt
