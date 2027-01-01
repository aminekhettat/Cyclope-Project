set -eu
for n in "$@"; do
 python3 cpu.py "carte-$n" python3 placer.py "$n"
done
