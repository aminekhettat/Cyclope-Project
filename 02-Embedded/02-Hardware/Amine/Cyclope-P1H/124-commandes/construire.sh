set -eu
export TMPDIR="${TMPDIR:-/tmp}"
v="$TMPDIR/h124";mkdir -p "$v"
python3 -B grille.py > "$v/grille"
g++ -std=c++20 -O2 foret.cpp -o "$v/foret"
SOLVEUR=foret VIDEO='ESP_EN DVDD' BONUS=1400 bash essai.sh M pont
mkdir -p "$v/M2"
cp "$v/M/pistes.txt" "$v/M2/"
python3 ajuster.py "$v/M2/pistes.txt"
bash mesurer.sh M2
python3 -B plans.py
python3 -B projection.py
python3 -B controle.py >verification.txt
python3 -B vue.py
python3 -B comparer.py
python3 -B croisements.py
