set -eu
for m in carte 030 confirmer reference experimental 1016 110 erc;do python3 cpu.py "163-$m" python3 essai.py "$m"; if [ "$m" = 030 ];then grep -Fq '"violations": []' 030.json || exit 1;fi;done
python3 cpu.py retour python3 retour.py
