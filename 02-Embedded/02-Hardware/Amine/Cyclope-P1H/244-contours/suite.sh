set -eu
python3 cpu.py precise python3 corriger.py
python3 cpu.py bibliotheque python3 bibliotheque.py
python3 cpu.py comparer python3 verifier.py
python3 cpu.py profils python3 profils244.py
python3 cpu.py erc kicad-cli sch erc --format=json --exit-code-violations -o test-reports/Contours/ERC.json Contours/Cyclope.kicad_sch
python3 cpu.py bilan python3 bilan.py
