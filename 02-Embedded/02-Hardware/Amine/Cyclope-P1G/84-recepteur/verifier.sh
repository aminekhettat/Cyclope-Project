set -eu
for src in KiCad/Marge/Principal ../83-blocage/KiCad/Protege; do
 name=$(basename "$src")
 kicad-cli sch erc --exit-code-violations -o "$name-erc.rpt" "$src.kicad_sch"
 kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o "$name-drc.rpt" "$src.kicad_pcb"
done
kicad-cli sch export pdf -o Principal.pdf KiCad/Marge/Principal.kicad_sch
kicad-cli sch export netlist --format kicadxml -o nets.xml KiCad/Marge/Principal.kicad_sch
sed -i "s|$PWD/||g" nets.xml
python3 controle.py
python3 bilan.py >bilan.txt
