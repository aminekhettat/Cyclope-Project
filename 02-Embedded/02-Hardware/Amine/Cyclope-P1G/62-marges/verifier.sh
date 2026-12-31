set -eu
python3 variante.py
p=KiCad/Marge/Principal
kicad-cli sch erc --exit-code-violations -o Marge-erc.rpt "$p.kicad_sch"
kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o Marge-drc.rpt "$p.kicad_pcb"
python3 controle.py
cmp ensemble.csv ../61-empilage/ensemble.csv
python3 chemins.py
python3 plans.py
d=$(mktemp -d)
sed 's@KiCad/Reprise/@KiCad/Marge/@;s/2.5+h/2.5196+h/;s/Thickness())==1$/Thickness())==1.0196/' ../54-reprise/enveloppes.py > "$d/formes.py"
python3 "$d/formes.py"
blender -b ../59-paire/Cyclope-Paire.blend --python-exit-code 1 --python assemblage.py
blender -b ../59-paire/Cyclope-Paire.blend --python-exit-code 1 --python passage.py
python3 bilan.py
