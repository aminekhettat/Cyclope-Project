set -eu
ulimit -c 0
python3 integrer.py >positions.txt
kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o drc.rpt KiCad/Touches.kicad_pcb
python3 controle.py
python3 enveloppes.py
python3 vue.py
blender -b ../66-fils/Cyclope-Fils.blend --python-exit-code 1 -P assemblage.py
