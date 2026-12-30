set -eu
d=$1
profile=reserve
variant=$2; rank=4.219; clk=4.23; if [ "$variant" != initial ];then clk=4.208;fi
mkdir -p "$d"
python3 ../30-liaisons/preparer.py "$d/KiCad" fin
if [ "$variant" != initial ];then python3 deplacer.py "$d/KiCad";fi
python3 ../33-vio/initial.py "$d/KiCad" "$profile" > "$d/input"
if [ "$variant" = double ];then python3 permutation.py "$d/KiCad";fi
python3 ../33-vio/extraire.py "$d/KiCad" >> "$d/input"
g++ -std=c++20 -O3 chemins.cpp -o "$d/route34"
(cd "$d"; ./route34 dense "${3:-41}" 0 "$rank" "$clk" < input)
python3 ../32-interne/poser.py "$d"
