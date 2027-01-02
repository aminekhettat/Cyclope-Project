set -eu
test "$(sha256sum ../333-angle/Correction/Cyclope.kicad_pcb | cut -d' ' -f1)" = 670fa682713199bfbe135e81fd806331648118345fcc93c8c890535fec83eff4
python3 cpu.py geometrie python3 geometrie.py
bash suite.sh
for p in J P; do bash calcul.sh "$p"; done
python3 cpu.py limites python3 limites.py
python3 cpu.py synthese python3 synthese.py
