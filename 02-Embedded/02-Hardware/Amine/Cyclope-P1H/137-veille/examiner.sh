set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
g++ -std=c++20 -O3 examiner.cpp -o "$d/examiner"
python3 -B ../124-commandes/grille.py |grep '^O ' > "$d/grille"
python3 diagnostic.py > "$d/liens"
"$d/examiner" 90 "$d/liens" "$@" < "$d/grille" |sed 's/ *$//' > Obstacles.csv
