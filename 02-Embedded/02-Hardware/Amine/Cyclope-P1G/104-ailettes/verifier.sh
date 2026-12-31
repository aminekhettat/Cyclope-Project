set -eu
mkdir -p essais
for target in "P90 ../90-fronts/KiCad/Marge/Principal" "V90 ../90-fronts/KiCad/Protege" "T21 ../21-humidite/KiCad/Limite/Touches" "S67 ../67-plages/Sonde/KiCad/Sonde";do
 set -- $target
 kicad-cli sch erc --exit-code-violations -o essais/$1-erc.rpt "$2.kicad_sch"
 kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o essais/$1-drc.rpt "$2.kicad_pcb"
done
blender -b ../95-faisceau/Banc90.blend --python-exit-code 1 -P ailettes.py
for s in A B; do blender -b Nervures$s.blend --python-exit-code 1 -P fusion.py;done
python3 controle.py >controle.txt
python3 banc.py
python3 bilan.py >bilan.txt
