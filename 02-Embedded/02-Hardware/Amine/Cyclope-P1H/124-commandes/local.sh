set -eu
v="$TMPDIR/h124";d="$v/$1";shift
mkdir -p "$d";cp garder.py "$v/grille" "$v/variables" "$v/base" "$d"
cd "$d"
python3 garder.py "$@" > net
../foret < net 2>log
cat socle routes.txt > pistes.txt
cat log
