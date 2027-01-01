set -eu
for r in 156 157; do
 for h in 0.08 0.04; do
  if ! test -s "Rappels-$r-$h.csv";then
   python3 cpu.py "Rappels-$r-$h" python3 rappels.py "$r" "$h"
  fi
 done
done
