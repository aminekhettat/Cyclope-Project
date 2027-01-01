set -eu
for m in sonde carte 030 reference experimental 1016 110 erc;do
 python3 cpu.py "170-$m" python3 pont.py "$m"
 if [ "$m" = 030 ];then grep -Fq '"violations": []' 030.json;fi
done
