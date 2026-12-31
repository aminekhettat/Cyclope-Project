set -eu
d=$1
case "$2" in
 Retours) python3 preparer.py "$d" ;;
 Separes) python3 separes.py "$d" ;;
 *) exit 2 ;;
esac
cp "$2.txt" "$d/ajouts"
touch "$d/fixe"
python3 ../38-dvp/poser.py "$d"
sed '/unconnected pads/q' "$d/drc.rpt"
