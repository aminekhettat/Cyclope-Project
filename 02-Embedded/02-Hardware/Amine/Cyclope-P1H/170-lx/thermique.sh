set -eu
for h in 0.01 0.0075; do
 for v in 164 170; do
  for n in LX1 LX2; do
   python3 cpu.py "thermique-$v-$h-$n" python3 chaleur.py "$v" "$h" "$n"
  done
 done
done
