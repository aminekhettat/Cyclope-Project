set -eu
cd KiCad
kicad-cli sch erc -o ../erc.rpt Cyclope.kicad_sch
kicad-cli pcb drc --schematic-parity --all-track-errors -o ../drc.rpt Cyclope.kicad_pcb
grep '^\[' ../drc.rpt|cut -d: -f1|sort|uniq -c
