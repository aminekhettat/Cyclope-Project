set -eu
v="$TMPDIR/h123"
mkdir -p "$v"
python3 -B depart.py
python3 -B grille.py > "$v/second"
bash check.sh
cp drc.rpt placement.rpt
g++ -std=c++20 -O3 route.cpp -o "$v/router"
bash priorites.sh > priorites.txt
cp "$v/router" "$v/syncrouter"
bash essai.sh
bash verifier.sh
