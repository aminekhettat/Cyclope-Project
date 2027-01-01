set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
# Ne pas confondre le plafond de visites avec une absence de trajet.
grep -q "++visits>210000" ../124-commandes/route.cpp
sed "s/if(f>=best||(++visits>210000\&\&!strict))break;/if(f>=best)break;/" ../124-commandes/route.cpp > "$d/recherche.hpp"
if grep -q "++visits>210000" "$d/recherche.hpp"; then exit 1; fi
g++ -std=c++20 -O3 -I"$d" examiner.cpp -o "$d/examiner"
python3 -B ../124-commandes/grille.py |grep '^O ' > "$d/grille"
python3 diagnostic.py > "$d/liens"
"$d/examiner" 90 "$d/liens" "$@" < "$d/grille" |sed 's/ *$//' > Obstacles.csv
