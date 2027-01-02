set -eu
python3 cpu.py carte python3 "$1"
for m in Projet ERC JLCPCB PCBWay; do
 python3 cpu.py "$m" python3 controle.py "$m"
done
