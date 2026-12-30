set -eu
d=$1
profile=$2
mkdir -p "$d"
python3 ../30-liaisons/preparer.py "$d/KiCad" fin
python3 initial.py "$d/KiCad" "$profile" > "$d/input"
python3 extraire.py "$d/KiCad" >> "$d/input"
g++ -std=c++20 -O3 chemins.cpp -o "$d/route32"
(cd "$d"; ./route32 "$profile" 41 0 < input)
python3 poser.py "$d"
