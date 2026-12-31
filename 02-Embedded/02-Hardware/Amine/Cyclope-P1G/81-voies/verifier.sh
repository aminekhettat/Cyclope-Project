set -eu
kicad-cli sch erc --exit-code-violations -o erc.rpt KiCad/Protege.kicad_sch
kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o drc.rpt KiCad/Protege.kicad_pcb
kicad-cli sch export netlist --format kicadxml -o nets.xml KiCad/Protege.kicad_sch
sed -i "s|$PWD/||g" nets.xml
python3 controle.py >controle.txt
python3 positions.py
blender -b ../80-effacement/Cyclope-Direct.blend --python-exit-code 1 -P assemblage.py -- --audit
python3 voisinage.py
python3 bilan.py >bilan.txt
