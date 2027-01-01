set -eu
for a in 20 50 100;do
 for t in 1e12 1000 100 10;do
  python3 cpu.py "J23-$a-$t" python3 partage.py "$a" "$t" 0.125
 done
done
for a in 20 100;do python3 cpu.py "fin-$a" python3 partage.py "$a" 10 0.0625; done
