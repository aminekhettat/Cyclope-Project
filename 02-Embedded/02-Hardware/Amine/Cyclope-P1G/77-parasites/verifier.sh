set -eu
python3 liaisons.py
kicad-cli sch export pdf -o Principal.pdf KiCad/Marge/Principal.kicad_sch
kicad-cli sch erc --exit-code-violations -o erc.rpt KiCad/Touches.kicad_sch
kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o drc.rpt KiCad/Touches.kicad_pcb
kicad-cli sch export netlist --format kicadxml -o nets.xml KiCad/Touches.kicad_sch
sed -i "s|$PWD/||g" nets.xml
python3 controle.py
python3 enveloppes.py
blender -b ../76-depart/Cyclope-Depart.blend --python-exit-code 1 -P assemblage.py
python3 bilan.py >bilan.txt
