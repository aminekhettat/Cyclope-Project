set -eu
python3 -B aligner.py
v="$TMPDIR/h122"
mkdir -p "$v"
g++ -std=c++20 -O3 route.cpp -o "$v/route"
python3 -B grille.py > "$v/grid"

(cd "$v"; ./route 1 <grid)
cp "$v/routes.txt" pistes.txt
python3 -B cuivre.py
python3 -B marquage.py
bash check.sh
python3 -B bilan.py
