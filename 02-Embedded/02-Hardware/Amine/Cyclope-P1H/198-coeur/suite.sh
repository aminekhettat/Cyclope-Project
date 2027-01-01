set -eu
for m in carte 030 reference experimental 1016 110 erc;do
 python3 cpu.py "198-$m" python3 carte.py "$m"
 if [ "$m" = 030 ];then grep -Fq '"violations": []' 030.json;fi
done
python3 cpu.py comparaison python3 comparer.py
for h in 0.04 0.02;do python3 cpu.py "DVDD-$h" python3 extraire.py "$h";done
