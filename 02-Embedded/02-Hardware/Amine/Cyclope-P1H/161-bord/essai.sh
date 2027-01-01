set -eu
for m in carte 030;do python3 cpu.py "$m" python3 bord.py "$m";done
