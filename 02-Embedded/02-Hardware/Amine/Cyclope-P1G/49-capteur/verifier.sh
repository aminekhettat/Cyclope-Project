set -eu
d=$1
python3 preparer.py "$@"
cp liaisons.txt "$d/ajouts"
touch "$d/fixe"
python3 ../38-dvp/poser.py "$d"
sed '/unconnected pads/q' "$d/drc.rpt"
