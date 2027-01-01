set -eu
export TMPDIR="${TMPDIR:-/tmp}"
v="$TMPDIR/h123"
mkdir -p "$v"
python3 -B depart.py
python3 -B grille.py > "$v/second"
bash check.sh
cp drc.rpt placement.rpt
g++ -std=c++20 -O3 route.cpp -o "$v/router"
mkdir -p "$v/neg"
cp "$v/router" "$v/neg/router"
cp synchro.py octet.py nappe.py eventail.py "$v/"
(cd "$v"
python3 eventail.py < second > fixe
python3 nappe.py < fixe > avecBus
python3 synchro.py < avecBus > impose
python3 octet.py < impose > video)
unset PARTIEL POWER
bash selection.sh 1
bash verifier.sh
