set -eu
for src in KiCad/Marge/Principal KiCad/Protege; do
 name=$(basename "$src")
 kicad-cli sch erc --exit-code-violations -o "$name-erc.rpt" "$src.kicad_sch"
 kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o "$name-drc.rpt" "$src.kicad_pcb"
 kicad-cli sch export pdf -o "$name.pdf" "$src.kicad_sch"
 kicad-cli sch export netlist --format kicadxml -o "$name.xml" "$src.kicad_sch"
 sed -i "s|$PWD/||g" "$name.xml"
done
python3 positions.py
python3 enveloppes.py
blender -b ../88-impulsion/Cyclope-Impulsion.blend --python-exit-code 1 -P assemblage.py
python3 voisinage.py
python3 proximite.py
python3 controle.py >controle.txt
python3 bilan.py >bilan.txt
python3 figure.py
