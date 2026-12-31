set -eu
python3 variante.py
p=KiCad/Passage/Principal
kicad-cli sch erc --exit-code-violations -o Passage-erc.rpt "$p.kicad_sch"
kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o Passage-drc.rpt "$p.kicad_pcb"
python3 chemins.py
d=$(mktemp -d)
sed 's@KiCad/Reprise/@KiCad/Passage/@' ../54-reprise/enveloppes.py > "$d/formes.py"
python3 "$d/formes.py"
blender -b ../57-coque/Cyclope-Jeux.blend --python-exit-code 1 --python assemblage.py
python3 controle.py
python3 bilan.py
python3 percages.py
cmp ensemble.csv ../55-telemetrie/ensemble.csv
