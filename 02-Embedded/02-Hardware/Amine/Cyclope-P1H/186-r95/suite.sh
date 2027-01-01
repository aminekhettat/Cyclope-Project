set -eu
python3 cpu.py grille python3 grille.py
for args in '10000 100 40' '10000 50 40' '4700 50 40' '2200 50 40' '1000 50 40' '4700 50 30' '1000 50 30'; do
 python3 cpu.py "front-${args// /-}" python3 point.py $args
done
