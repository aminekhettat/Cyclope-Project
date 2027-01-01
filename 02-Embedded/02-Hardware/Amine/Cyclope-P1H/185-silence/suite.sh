set -eu
for args in '30 100 0' '30 100 1' '30 50 0' '30 50 1' '15 50 0' '15 50 1';do
 python3 cpu.py "silence-${args// /-}" python3 silence.py $args
done
