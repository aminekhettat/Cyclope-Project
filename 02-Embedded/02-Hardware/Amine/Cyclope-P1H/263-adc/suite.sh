set -eu
for net in AL1 AL2 GND; do
 for fab in J P; do
  test -s "$fab-$net-Z.csv" || python3 cpu.py "$fab-$net" python3 extraire.py "$fab" "$net"
 done
done
