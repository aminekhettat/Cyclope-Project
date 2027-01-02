set -eu
python3 cpu.py preparation python3 generer.py
python3 lancer.py
python3 cpu.py depouillement python3 bilan.py
