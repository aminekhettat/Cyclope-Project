set -eu
for m in marges generer;do python3 cpu.py "164-$m" python3 "$m.py";done
python3 lancer.py
python3 cpu.py 164-verifier python3 verifier.py
