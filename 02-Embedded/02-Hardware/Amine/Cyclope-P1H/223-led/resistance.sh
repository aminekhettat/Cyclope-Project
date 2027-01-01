set -eu
for net in CHGLED VRTC;do
 for h in 0.04 0.02;do
  for rev in 164 223;do
   python3 cpu.py "$rev-$net-$h" python3 resistance.py "$rev" "$net" "$h"
  done
 done
done
