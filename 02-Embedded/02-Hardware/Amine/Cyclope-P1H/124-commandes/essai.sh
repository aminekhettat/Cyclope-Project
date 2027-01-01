set -eu
v="$TMPDIR/h124"
d="$v/$1";shift
mkdir -p "$d";cp preparer.py "$d";cp ../123-departs/pistes.txt "$d/source";cp "$v/grille" "$d"
cd "$d"
python3 preparer.py "$@" > net
../${SOLVEUR:-router} "${ITER:-1}" <net 2>log
cat fixes routes.txt > pistes.txt
tail -1 log;grep '^#' routes.txt|cut -d' ' -f2|xargs
