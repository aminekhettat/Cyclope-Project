set -eu
python3 cpu.py 159-carte python3 passage.py carte
for m in reference experimental 1016 110 erc;do
 python3 cpu.py "159-$m" python3 passage.py "$m"
done
for spec in 'GND 0.20' 'GND 0.14' 'V33 0.16' 'V33 0.11';do
 set -- $spec
 python3 cpu.py "159-$1-$2" python3 extraire.py "$@"
done
for s in bilan marges controle_plans;do
 python3 cpu.py "159-$s" python3 "$s.py"
done
