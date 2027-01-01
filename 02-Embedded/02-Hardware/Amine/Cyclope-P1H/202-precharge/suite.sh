set -eu
for h in 0.20 0.14;do python3 cpu.py "GND-$h" python3 extraire.py GND "$h";done
for h in 0.04 0.02;do python3 cpu.py "VIN_D-$h" python3 extraire.py VIN_D "$h";done
