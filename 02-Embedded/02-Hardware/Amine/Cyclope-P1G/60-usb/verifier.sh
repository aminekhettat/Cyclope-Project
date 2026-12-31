set -eu
python3 variante.py
p=KiCad/Couloir/Principal
kicad-cli sch erc --exit-code-violations -o Couloir-erc.rpt "$p.kicad_sch"
kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o Couloir-drc.rpt "$p.kicad_pcb"
python3 chemins.py
d=$(mktemp -d)
sed 's@KiCad/Reprise/@KiCad/Couloir/@' ../54-reprise/enveloppes.py > "$d/formes.py"
python3 "$d/formes.py"
python3 controle.py
cmp ensemble.csv ../55-telemetrie/ensemble.csv
python3 plans.py
cmp corps.csv ../59-paire/corps.csv
python3 reseaux.py
python3 bilan.py
python3 schema.py
