set -eu
python3 cpu.py plages python3 boucle.py
python3 cpu.py generation python3 banc.py
python3 lancer.py
python3 cpu.py LTspice python3 verifier.py
python3 cpu.py verification python3 comparer.py
