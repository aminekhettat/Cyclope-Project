set -eu
for spec in '156 GND 0.20' '156 GND 0.14' '156 VSYS 0.08' '156 VSYS 0.04' '156 V33 0.16' '156 V33 0.11' '156 DOVDD 0.08' '156 DOVDD 0.04' '157 DOVDD 0.08' '157 DOVDD 0.04'
do
 set -- $spec
 if ! test -s "$1-$2-$3.csv"; then
  python3 cpu.py "$1-$2-$3" python3 ports.py "$@"
 fi
done
