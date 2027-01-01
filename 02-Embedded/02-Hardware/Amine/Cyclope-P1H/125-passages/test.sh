set -eu
python3 -B sorties.py
python3 -B cuivre.py
bash check.sh
python3 -B bilan.py
python3 -B projection.py
