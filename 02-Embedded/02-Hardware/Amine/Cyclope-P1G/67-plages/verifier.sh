set -eu
python3 schema.py
python3 cuivre.py
kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o drc.rpt KiCad/Protege.kicad_pcb
python3 positions.py
python3 sonde.py
python3 controle.py >controle.txt
python3 dimension.py > recherche.txt
python3 bilan.py > bilan.txt
python3 lecture.py
