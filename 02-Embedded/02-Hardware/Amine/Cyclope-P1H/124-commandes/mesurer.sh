set -eu
d="$TMPDIR/h124/$1";cp "$d/pistes.txt" .
python3 -B cuivre.py
bash check.sh
python3 -B bilan.py
python3 -B dimension.py
cp *.csv *.rpt KiCad/Cyclope.kicad_pcb "$d/"
