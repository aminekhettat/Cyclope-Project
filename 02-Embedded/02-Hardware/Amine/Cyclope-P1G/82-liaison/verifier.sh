set -eu
blender -b ../80-effacement/Cyclope-Direct.blend --python-exit-code 1 -P assemblage.py
python3 controle.py
python3 bilan.py cable82 >bilan.txt
python3 bilan.py front82 >front.txt
