set -eu
for m in carte confirmer 030 reference experimental 1016 110 erc;do python3 cpu.py "162-$m" python3 essai.py "$m";done
python3 cpu.py retour python3 retour.py
