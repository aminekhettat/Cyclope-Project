set -eu
python3 cpu.py carte python3 diode.py
python3 cpu.py Projet python3 controle.py Projet
python3 lecture.py lecture python3 lire.py >ecarts.txt
