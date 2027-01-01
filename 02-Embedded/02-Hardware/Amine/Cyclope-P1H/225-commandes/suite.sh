set -eu
for m in carte 030 reference experimental 1016 110 erc;do
 python3 cpu.py "225-$m" python3 carte225.py "$m"
 if [ "$m" = 030 ];then grep -Fq '"violations": []' 030.json;fi
done
