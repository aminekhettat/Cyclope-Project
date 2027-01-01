set -eu
bash essai.sh
for m in reference experimental 1016 110 erc;do python3 cpu.py "$m" python3 bord.py "$m";done
