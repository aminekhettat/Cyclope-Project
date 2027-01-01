set -eu
for cas in '179 0.04' '198 0.04' '179 0.02' '198 0.02' '198 0.14'; do
 python3 cpu.py "boucle-${cas// /-}" python3 boucle.py $cas
done
