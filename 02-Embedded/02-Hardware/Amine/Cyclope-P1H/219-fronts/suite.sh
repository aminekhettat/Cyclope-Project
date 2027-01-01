set -eu
python3 cpu.py generer python3 generer.py
for cap in 1.0 0.5;do
 for h in 0.125 0.0625;do python3 cpu.py "front-$cap-$h" python3 fronts.py "$h" "$cap";done
done
