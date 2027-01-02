set -eu
python3 cpu.py calage python3 calage.py
for m in Projet ERC JLCPCB PCBWay;do python3 cpu.py "$m" python3 controle.py "$m";done
python3 lecture.py inventaire python3 verification.py --inscrire --inventaire
