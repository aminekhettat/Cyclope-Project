set -eu
python3 controle.py
python3 enveloppes.py
blender -b ../75-integration/Cyclope-Commandes.blend --python-exit-code 1 -P assemblage.py
kicad-cli sch export pdf -o Principal.pdf KiCad/Marge/Principal.kicad_sch
python3 bilan.py >bilan.txt
