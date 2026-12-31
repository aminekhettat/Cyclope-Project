set -eu
d=$1
mkdir -p "$d"
python3 ../30-liaisons/preparer.py "$d/KiCad" fin
python3 ../34-horloges/deplacer.py "$d/KiCad"
python3 ../37-donnees/initial.py "$d/KiCad" reserve > "$d/brut"
python3 ../34-horloges/permutation.py "$d/KiCad"
python3 decalage.py "$d/KiCad" "$2"
python3 ../33-vio/extraire.py "$d/KiCad" >> "$d/brut"
python3 guides.py > "$d/guides"
python3 entree.py "$d" > "$d/input"
