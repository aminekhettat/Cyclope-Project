set -eu
for prog in charges thermique lecture; do
 python3 cpu.py "$prog-$1" python3 "$prog.py" "$1"
done
