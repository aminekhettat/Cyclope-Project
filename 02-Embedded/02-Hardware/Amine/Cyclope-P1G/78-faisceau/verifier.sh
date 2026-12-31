set -eu
blender -b ../77-parasites/Cyclope-Filtre.blend --python-exit-code 1 -P assemblage.py -- --audit
python3 controle.py
python3 vue.py
python3 bilan.py >bilan.txt
