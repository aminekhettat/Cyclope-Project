set -eu
python3 cpu.py masse python3 masse.py
bash extraction.sh
bash simulation.sh
python3 cpu.py bilan python3 bilan.py
python3 cpu.py domaine python3 domaine.py
