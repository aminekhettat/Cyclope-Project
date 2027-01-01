set -eu
bash extraction.sh
python3 cpu.py grille python3 grille.py
python3 cpu.py banc python3 spice.py
python3 lancer.py
bash fronts.sh
python3 cpu.py lecture python3 lecture.py
