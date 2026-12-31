set -eu
mkdir -p essais
for target in "P90 ../90-fronts/KiCad/Marge/Principal" "V90 ../90-fronts/KiCad/Protege" "T21 ../21-humidite/KiCad/Limite/Touches" "S67 ../67-plages/Sonde/KiCad/Sonde" "P93 ../93-protection/KiCad/Marge/Principal" "V93 ../93-protection/KiCad/Protege";do
 set -- $target
 kicad-cli sch erc --exit-code-violations -o essais/$1-erc.rpt "$2.kicad_sch"
 kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o essais/$1-drc.rpt "$2.kicad_pcb"
 kicad-cli sch export netlist --format kicadxml -o essais/$1.xml "$2.kicad_sch"
 sed -i "s|$PWD/||g;s|$(dirname "$PWD")/|../|g" essais/$1.xml
done
python3 interface.py >controle.txt
blender -b ../90-fronts/Cyclope-Fronts.blend --python-exit-code 1 -P passage.py
blender -b ../93-protection/Cyclope-Protection.blend --python-exit-code 1 -P passage.py
for n in ../90-fronts/Cyclope-Fronts.blend ../93-protection/Cyclope-Protection.blend;do blender -b "$n" --python-exit-code 1 -P correction.py;done
for n in Banc90.blend Banc93.blend;do blender -b "$n" --python-exit-code 1 -P passage.py;done
for n in Banc90.blend Banc93.blend;do blender -b "$n" --python-exit-code 1 -P relatif.py;done
python3 bilan.py >bilan.txt
