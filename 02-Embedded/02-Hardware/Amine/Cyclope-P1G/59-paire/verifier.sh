set -eu
python3 variante.py
p=KiCad/Paire/Principal
kicad-cli sch erc --exit-code-violations -o Paire-erc.rpt "$p.kicad_sch"
kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o Paire-drc.rpt "$p.kicad_pcb"
python3 chemins.py
d=$(mktemp -d)
sed 's@KiCad/Reprise/@KiCad/Paire/@' ../54-reprise/enveloppes.py > "$d/formes.py"
python3 "$d/formes.py"
blender -b ../58-esd/Cyclope-ESD.blend --python-exit-code 1 --python assemblage.py
python3 controle.py
python3 bilan.py
python3 percages.py
cmp ensemble.csv ../55-telemetrie/ensemble.csv
python3 plans.py
