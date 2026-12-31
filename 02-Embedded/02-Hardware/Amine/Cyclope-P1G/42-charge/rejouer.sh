set -eu
d=$1
mkdir -p "$d"
bash ../41-arret/compiler.sh "$d"
bash route.sh "$d" 'BQ_ILIM PG_N USB500 CHG_N'
cmp "$d/routes.txt" Charge.txt
