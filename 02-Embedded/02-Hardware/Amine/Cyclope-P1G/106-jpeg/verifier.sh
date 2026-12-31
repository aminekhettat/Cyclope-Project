set -eu
d=$(mktemp -d)
for src in ../90-fronts/KiCad/Marge/Principal ../90-fronts/KiCad/Protege;do
 n=$(basename "$src")
 kicad-cli sch erc --exit-code-violations -o "$n-erc.rpt" "$src.kicad_sch"
 kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o "$n-drc.rpt" "$src.kicad_pcb"
 kicad-cli sch export netlist --format kicadxml -o "$d/$n.xml" "$src.kicad_sch"
done
python3 ../105-chronometrage/verification.py "$d" >controle.txt
g++ -std=c++17 -Wall -Wextra -Werror -fsanitize=undefined,address test.cpp -ljpeg -o "$d/test"
"$d/test" >comparaison.csv
cp flux106.cir "$d/orig.cir"
python3 banc.py
cmp "$d/orig.cir" flux106.cir
python3 bilan.py >bilan.txt
