set -eu
for m in carte 030 reference experimental 1016 110 erc;do
 python3 cpu.py "178-$m" python3 essai178.py "$m"
done
python3 cpu.py comparaison python3 comparer.py
for h in 0.04 0.02;do python3 cpu.py "AL1-$h" python3 extraire.py "$h";done
