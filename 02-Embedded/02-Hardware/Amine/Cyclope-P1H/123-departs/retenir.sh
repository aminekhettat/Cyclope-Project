set -eu
v="$TMPDIR/h123"
cat "$v"/{sorties,entrees,sync,bits,neg/routes.txt} > "$v/neg/initial"
python3 -B largeur.py "$v/neg/initial" "$v/second"
python3 -B cuivre.py
python3 -B marquage.py
bash check.sh
python3 -B bilan.py
