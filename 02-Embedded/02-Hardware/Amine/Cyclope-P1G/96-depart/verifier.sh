set -eu
python3 variante.py
for src in KiCad/Marge/Principal KiCad/Protege; do
 name=$(basename "$src")
 kicad-cli sch erc --exit-code-violations -o "$name-erc.rpt" "$src.kicad_sch"
 kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o "$name-drc.rpt" "$src.kicad_pcb"
 kicad-cli sch export pdf -o "$name.pdf" "$src.kicad_sch"
 kicad-cli sch export netlist --format kicadxml -o "$name.xml" "$src.kicad_sch"
 sed -i "s|$PWD/||g" "$name.xml"
done
python3 controle.py >controle.txt
python3 enveloppes.py
blender -b ../95-faisceau/Banc90.blend --python-exit-code 1 -P assemblage.py
blender -b Cyclope-Depart.blend --python-exit-code 1 -P passage.py
cmp passage96b.csv <(sed 's/;SYS;/;SYS_V;/' ../95-faisceau/passage90b.csv)
python3 bilan.py >bilan.txt
