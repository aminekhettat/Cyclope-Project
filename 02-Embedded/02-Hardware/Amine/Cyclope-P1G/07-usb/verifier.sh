set -eu
python3 bord.py
python3 verifier.py
kicad-cli sch erc -o erc.rpt KiCad/P1A.kicad_sch
blender --factory-startup -b -t 3 --python-exit-code 1 -P modele.py
blender --factory-startup -b Cyclope-USB.blend --python-exit-code 1 -P contacts.py -P tolerance.py
python3 mesurer.py
