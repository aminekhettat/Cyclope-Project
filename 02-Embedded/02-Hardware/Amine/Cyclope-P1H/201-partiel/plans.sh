set -eu
for cas in 179 201;do
 export PCB="$BS_SESSION_TMP/pcb$cas"
 if [ "$cas" = 179 ];then cp -r ../179-diagonale/Diagonale "$PCB";else cp -r Partiel "$PCB";fi
 sed "s/rev=\"182\"/rev=\"$cas\"/" ../182-couloir/tension.py > "$BS_SESSION_TMP/plan.py"
 for h in 0.16 0.11;do python3 cpu.py "V33-$cas-$h" python3 "$BS_SESSION_TMP/plan.py" V33 "$h";done
done
python3 cpu.py rapport_plan python3 plan.py
