set -eu
python3 variante.py
p=KiCad/Standard/Principal
kicad-cli sch erc --exit-code-violations -o Standard-erc.rpt "$p.kicad_sch"
kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o Standard-drc.rpt "$p.kicad_pcb"
python3 controle.py
cmp ensemble.csv ../60-usb/ensemble.csv
python3 chemins.py
python3 plans.py
python3 bilan.py
python3 variantes.py
