set -eu
python3 cpu.py bilan python3 bilan.py
python3 cpu.py derivation python3 fronts.py
python3 lancer.py Fronts
python3 cpu.py lecture python3 controle_front.py
