set -eu
python3 cpu.py marges python3 rapport.py
python3 ../174-horloge/lancer.py Bus179 Front179
python3 cpu.py lecture python3 lecture.py
