set -eu
for m in carte erc 030 reference experimental 1016 110 verifier;do
 python3 cpu.py "165-$m" python3 copie.py "$m"
done
