set -eu
for m in marges generer;do python3 cpu.py "161-$m" python3 "$m.py";done
python3 lancer.py
python3 cpu.py 161-verifier python3 verifier.py
python3 cpu.py 161-domaine python3 domaine.py
python3 cpu.py comparaison python3 comparer.py
