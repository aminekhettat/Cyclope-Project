set -eu
python3 schema.py
python3 cuivre.py
kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o drc.rpt KiCad/Protege.kicad_pcb
python3 positions.py
python3 sonde.py
python3 controle.py >controle.txt
python3 bilan.py >bilan.txt
for r in .28 .18; do
 blender -b ../63-inhibition/Cyclope-Double.blend --python-exit-code 1 --python assemblage.py -- "$r"
done
