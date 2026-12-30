set -eu
d=$1
profile=$2
mkdir -p "$d"
python3 ../30-liaisons/preparer.py "$d/KiCad" fin
python3 initial.py "$d/KiCad" "$profile" > "$d/input"
python3 extraire.py "$d/KiCad" >> "$d/input"
g++ -std=c++20 -O3 chemins.cpp -o "$d/route33"
(cd "$d"; ./route33 dense "${3:-41}" 0 < input)
python3 ../32-interne/poser.py "$d"
