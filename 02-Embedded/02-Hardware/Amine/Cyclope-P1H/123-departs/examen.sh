set -eu
v="$TMPDIR/h123"
order="USB5 VBUS VSYS GND BAT V33 AVDD"
(cd "$v";ORDER="$order" ./router 1 <second 2>journal)
cp "$v/routes.txt" pistes.txt
python3 -B cuivre.py
bash check.sh
python3 -B bilan.py
