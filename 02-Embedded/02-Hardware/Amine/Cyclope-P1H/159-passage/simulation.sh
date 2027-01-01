set -eu
python3 cpu.py budget python3 budget.py
python3 cpu.py generation python3 generer.py
python3 lancer.py
python3 cpu.py verification python3 verifier.py
