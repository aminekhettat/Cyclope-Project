#!/bin/bash
set -eu
d=$(mktemp -d)
python3 -B volumes.py "$d/Copie" > volumes.txt
kicad-cli fp export svg --layers F.Cu,F.Fab,F.CrtYd,F.Silkscreen -o Dessins Etude.pretty
kicad-cli sym export svg -s U3 -o Dessins "$d/Copie/P1A.kicad_sym"
ret=0
kicad-cli sch erc --exit-code-violations -o "$d/erc.rpt" "$d/Copie/P1A.kicad_sch" || ret=$?
test "$ret" -eq 5
test "$(grep -c '^\[pin_not_connected\]' "$d/erc.rpt")" -eq 10
kicad-cli pcb drc --schematic-parity --exit-code-violations --all-track-errors -o "$d/drc.rpt" "$d/Copie/P1A.kicad_pcb"
for n in erc drc;do sed "s|$d/Copie/||g" "$d/$n.rpt" > "$n.rpt";done
kicad-cli pcb export vrml --units mm --models-dir modeles --models-relative -o "$d/Copie.wrl" "$d/Copie/P1A.kicad_pcb"
grep -E 'DLA0010A|DFE201610P_B' "$d/Copie.wrl" >> volumes.txt
sed -i 's/[[:blank:]]*$//' Dessins/*.svg
