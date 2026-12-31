set -eu
d=$1
mkdir -p "$d"
bash compiler.sh "$d"
bash route.sh "$d" 'STOP BAT_SCL'
cmp "$d/routes.txt" Arret.txt
