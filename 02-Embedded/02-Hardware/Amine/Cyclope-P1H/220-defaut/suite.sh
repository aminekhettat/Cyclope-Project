set -eu
for cas in 'VIN_D 0.04' 'VIN_D 0.02' 'DVDD 0.04' 'DVDD 0.02' 'GND 0.20' 'GND 0.14'; do
 python3 cpu.py "${cas// /-}" python3 extraire.py $cas
done
python3 cpu.py transfert python3 ../194-reservoir/charge.py
