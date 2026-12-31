#!/bin/bash
set -eu
d=$(mktemp -d)
mkdir -p "$d/64-reprise"
ln -s "$PWD/../12-interface" "$d/12-interface"
ln -s "$PWD/../64-reprise/KiCad" "$d/64-reprise/KiCad"
head -n 55 ../64-reprise/controle.py > "$d/64-reprise/controle.py"
(cd "$d/64-reprise" && python3 controle.py)
cp "$d"/64-reprise/{interfaces.csv,Reserve-*.rpt} .
g++ -std=c++17 -Wall -Wextra -Werror -fsanitize=address,undefined -O1 -o "$d/test" test.cpp
"$d/test"
kicad-cli sch export netlist --format kicadxml -o "$d/nets.xml" ../64-reprise/KiCad/Reserve/Principal.kicad_sch
python3 bilan.py "$d/nets.xml"
