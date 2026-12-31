set -eu
d=$1
layers=$2
ordre=$3
mkdir -p "$d"
python3 ../30-liaisons/preparer.py "$d/KiCad" fin
python3 ../34-horloges/deplacer.py "$d/KiCad"
init=../33-vio/initial.py
if [ "$layers" = 8 ];then init=initial.py;fi
python3 "$init" "$d/KiCad" reserve > "$d/brut"
python3 ../34-horloges/permutation.py "$d/KiCad"
python3 ../33-vio/extraire.py "$d/KiCad" >> "$d/brut"
python3 entree.py "$d" > "$d/input"
g++ -std=c++20 -O3 chemins.cpp -o "$d/route37"
(cd "$d"; ./route37 dense 41 0 IVPCMAG 0 "$ordre" 4.18 4.18 "$layers" 1 < input;mv routes.txt ajouts;cat fixe ajouts > routes.txt)
if [ "$layers" = 8 ];then python3 centrer.py "$d";cat "$d/fixe" "$d/ajouts" > "$d/routes.txt";fi
python3 poser.py "$d"
