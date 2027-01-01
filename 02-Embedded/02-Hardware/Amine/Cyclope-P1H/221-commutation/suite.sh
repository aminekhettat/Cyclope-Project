set -eu
for retour in 20 30 10; do
 for r in 175 120;do python3 cpu.py "charge-$retour-$r" python3 essai.py "$retour" "$r";done
done
