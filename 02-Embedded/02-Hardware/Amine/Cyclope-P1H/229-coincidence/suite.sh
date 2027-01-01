set -eu
for div in 12 24; do
 for mode in repos tx 0 250 1000; do
  python3 cpu.py "$mode-$div" python3 transition.py "$mode" "$div"
 done
done
