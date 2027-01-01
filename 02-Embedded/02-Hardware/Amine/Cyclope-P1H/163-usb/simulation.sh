set -eu
for m in marges generer;do python3 cpu.py "163-$m" python3 "$m.py";done
python3 lancer.py
python3 cpu.py 163-verifier python3 verifier.py
