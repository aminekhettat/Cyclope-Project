set -eu
d=$(mktemp -d)
python3 extraire.py >"$d/in"
g++ -std=c++17 -O3 faces.cpp -o "$d/faces"
"$d/faces" <"$d/in" >ajouts.txt
python3 construire.py
src=KiCad/Quatre/Principal
python3 ../108-contraintes/verifier.py "$src.kicad_pcb" ../90-fronts/KiCad/Protege.kicad_pcb ../21-humidite/KiCad/Limite/Touches.kicad_pcb ../67-plages/Sonde/KiCad/Sonde.kicad_pcb >contraintes.txt
kicad-cli sch erc --exit-code-violations -o erc.rpt "$src.kicad_sch"
kicad-cli pcb drc --all-track-errors --schematic-parity -o drc.rpt "$src.kicad_pcb"
python3 liaisons.py
python3 cuivre.py
python3 banc.py
python3 bilan.py >bilan.txt
