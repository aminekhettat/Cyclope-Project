set -eu
for cas in Fixe Protege Libre;do
 python3 cpu.py "in2-$cas" python3 potentiel.py "$cas"
done
