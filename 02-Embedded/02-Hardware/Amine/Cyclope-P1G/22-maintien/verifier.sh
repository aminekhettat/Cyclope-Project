set -eu
carte=../21-humidite/KiCad/Flanc100/Protege
kicad-cli sch erc --exit-code-violations -o erc.rpt "$carte.kicad_sch"
kicad-cli pcb drc --all-track-errors --schematic-parity --exit-code-violations -o drc.rpt "$carte.kicad_pcb"
python3 appuis.py
blender -b ../18-integration/Cyclope-Lateral.blend -t 2 --python-exit-code 1 -P maintien.py -P ../07-usb/contacts.py -P ../18-integration/limites.py
