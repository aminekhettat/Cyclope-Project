set -eu
d=$(mktemp -d)
for i in ../55-telemetrie/KiCad/Telemetrie/Principal ../24-detrompage/KiCad/Protege ../21-humidite/KiCad/Limite/Touches
do
 n=$(basename "$i")
 kicad-cli sch erc --exit-code-violations -o "$d/$n.erc" "$i.kicad_sch"
 kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o "$d/$n.drc" "$i.kicad_pcb"
done
sed 's@KiCad/Reprise/@../55-telemetrie/KiCad/Telemetrie/@' ../54-reprise/enveloppes.py > "$d/formes.py"
python3 "$d/formes.py"
cmp corps.csv ../54-reprise/corps.csv
blender -b ../54-reprise/Cyclope-Reprise.blend --python-exit-code 1 --python contact.py
python3 bilan.py
