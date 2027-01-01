set -eu
for m in carte reference 110 experimental 1016 erc;do
 python3 cpu.py "160-$m" python3 renforcer.py "$m"
done
