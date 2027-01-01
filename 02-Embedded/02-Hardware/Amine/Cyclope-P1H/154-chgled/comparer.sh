set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp -a KiCad/. "$d/"
cp essai/Cyclope.kicad_{pro,dru} "$d/"
kicad-cli pcb drc --schematic-parity --all-track-errors -o essai/drc.rpt "$d/Cyclope.kicad_pcb"
