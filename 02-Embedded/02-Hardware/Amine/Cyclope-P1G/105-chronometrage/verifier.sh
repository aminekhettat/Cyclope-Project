set -eu
d=$(mktemp -d)
for src in ../90-fronts/KiCad/Marge/Principal ../90-fronts/KiCad/Protege;do
 n=$(basename "$src")
 kicad-cli sch erc --exit-code-violations -o "$n-erc.rpt" "$src.kicad_sch"
 kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o "$n-drc.rpt" "$src.kicad_pcb"
 kicad-cli sch export netlist --format kicadxml -o "$d/$n.xml" "$src.kicad_sch"
done
python3 verification.py "$d" >controle.txt
g++ -std=c++17 -Wall -Wextra -Werror -fsanitize=undefined,address test.cpp -o "$d/test"
"$d/test"
python3 lire.py exemple.txt "$d/exemple.csv" >exemple-resultat.txt
python3 - <<'PY'
from lire import lire
a=open('exemple.txt').readlines()
assert list(lire(a))[2]['age_fin_us']==41000
for x in ([a[0],a[2]],a+a,[a[0].replace('9000,12000','13000,12000')],['autre']):
 try:list(lire(x))
 except ValueError:continue
 raise AssertionError(x)
PY
python3 bilan.py >bilan.txt
python3 thermique.py >thermique.txt
