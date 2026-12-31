set -eu
d=$1
mkdir -p "$d"
python3 place.py "$d/KiCad"
bash compiler.sh "$d"
bash route.sh "$d" 'SRC_PCLK SRC_VSYNC SRC_HREF MCLK_ESP PRE HREF AVDD GND EANA'
cmp "$d/ajouts" Serie.txt
