set -eu
python3 cpu.py diametres python3 placement.py
for m in Projet ERC JLCPCB PCBWay;do python3 cpu.py "$m" python3 controle.py "$m";done
python3 lecture.py contacts python3 contacts.py
python3 lecture.py comparaison python3 bilan.py
python3 lecture.py inventaire python3 verification.py --inscrire --inventaire
