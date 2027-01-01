set -eu
python3 -B modifications.py
python3 -B reprise_texte.py
python3 -B cuivre.py
bash check.sh
python3 -B bilan.py
