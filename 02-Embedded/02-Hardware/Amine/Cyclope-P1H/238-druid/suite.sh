set -eu
for n in "$@"; do
 python3 cpu.py "creation-$n" python3 generer.py "$n"
 python3 cpu.py "profils-$n" python3 profils.py "$n"
done
