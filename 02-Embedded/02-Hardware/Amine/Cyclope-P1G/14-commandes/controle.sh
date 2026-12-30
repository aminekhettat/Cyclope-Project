set -eu
python3 schema.py
bash verifier.sh
python3 rappel.py
python3 positions.py
python3 appui.py
python3 levier.py
blender -b --factory-startup -t 3 --python-exit-code 1 -P dessus.py
blender -b --factory-startup Cyclope-Commandes.blend --python-exit-code 1 -P ../07-usb/contacts.py -P tolerance.py
