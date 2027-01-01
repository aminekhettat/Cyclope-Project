set -eu
python3 cpu.py budget python3 budget.py
for h in 0.04 0.02;do python3 cpu.py "AL1-35-$h" python3 sensibilite.py "$h"; done
python3 cpu.py moins python3 moins.py
python3 lancer.py Moins
python3 cpu.py lecture python3 lecture.py
