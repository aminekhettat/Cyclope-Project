set -eu
python3 cpu.py copie python3 copie.py
python3 cpu.py nomenclature python3 audit.py
for m in ERC Projet JLCPCB PCBWay; do
 python3 cpu.py "$m" python3 controle.py "$m"
done
