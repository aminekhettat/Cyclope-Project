set -eu
for m in diagnostic carte 030 reference experimental 1016 110 erc;do
 python3 cpu.py "223-$m" python3 carte.py "$m"
 if [ "$m" = 030 ];then grep -Fq '"violations": []' 030.json;fi
done
