set -eu
d=$1
profile=reserve
variant=$2
mkdir -p "$d"
python3 ../30-liaisons/preparer.py "$d/KiCad" fin
if [ "$variant" != initial ];then python3 ../34-horloges/deplacer.py "$d/KiCad";fi
python3 ../33-vio/initial.py "$d/KiCad" "$profile" > "$d/input"
if [ "$variant" = double ];then python3 ../34-horloges/permutation.py "$d/KiCad";fi
python3 ../33-vio/extraire.py "$d/KiCad" >> "$d/input"
g++ -std=c++20 -O3 chemins.cpp -o "$d/route35"
(cd "$d"; ./route35 dense "${3:-41}" 0 IVPCMAG 7 < input)
python3 ../32-interne/poser.py "$d"
