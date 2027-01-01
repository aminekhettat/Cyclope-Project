set -eu
python3 -B schema.py
(cd KiCad
kicad-cli sch erc -o ../erc.rpt Cyclope.kicad_sch
kicad-cli sch export netlist --format kicadxml -o ../nets.xml Cyclope.kicad_sch
kicad-cli sch export pdf -o ../Schema.pdf Cyclope.kicad_sch)
python3 -B audit.py
