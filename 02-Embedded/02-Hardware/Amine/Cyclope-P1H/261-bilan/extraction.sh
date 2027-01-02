set -eu
python3 cpu.py empreintes python3 cuivre.py
if [ -e test-reports/Entrees.csv ]; then cmp Cuivres.csv test-reports/Entrees.csv; else cp Cuivres.csv test-reports/Entrees.csv; fi
export PCB
here="$PWD"
while IFS=';' read -r name net source suite; do
 if [ "$name" != "$source" ] || [ "$name" = H227 ]; then continue; fi
 PCB="$BS_SESSION_TMP/$name"
 item=$(ls ../232-courant/J-"$net"-*-Z.csv|head -1)
 step=$(basename "$item"|cut -d- -f3)
 for fab in J P; do
  file="$fab-$net-$step-Z.csv"
  if test -f "test-reports/$name/$file" && cmp -s Cuivres.csv test-reports/Entrees.csv; then continue; fi
  python3 cpu.py "$name-$fab-$net" bash -c 'cd "$BS_SESSION_TMP/travail" && exec python3 "$@"' _ "$here/../232-courant/extraction.py" "$fab" "$net" "$step"
  cp "$BS_SESSION_TMP/travail/$file" "test-reports/$name/"
 done
done < Cuivres.csv
