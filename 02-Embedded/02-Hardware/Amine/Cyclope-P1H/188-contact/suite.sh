set -eu
for args in '20 20' '30 10' '10 30' '14 14' '13 13' '15 13' '25 11'; do
 python3 cpu.py "J2-${args// /-}" python3 contact.py $args
done
