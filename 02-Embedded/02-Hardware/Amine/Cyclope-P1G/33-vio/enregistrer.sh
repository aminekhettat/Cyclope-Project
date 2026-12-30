set -eu
d="$1"
a="$2"
cp -r "$d/KiCad" "KiCad/$a"
cp "$d/routes.txt" "$a.txt"
kicad-cli sch erc --exit-code-violations -o "$a-erc.rpt" "KiCad/$a/Principal.kicad_sch"
kicad-cli pcb drc --all-track-errors --schematic-parity -o "$a-drc.rpt" "KiCad/$a/Principal.kicad_pcb"
