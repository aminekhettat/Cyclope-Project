set -eu
for v in 174 179 182; do
 python3 cpu.py "RC-$v" python3 rc.py "$v" .125 1
done
for s in 1 0.5;do python3 cpu.py "fin-182-$s" python3 rc.py 182 .0625 "$s";done
