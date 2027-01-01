set -eu
export PCB="$BS_SESSION_TMP/pcb"
cp -r Commandes "$PCB"
sed 's/rev="182"/rev="225"/' ../182-couloir/tension.py > "$BS_SESSION_TMP/plan.py"
for h in 0.16 0.11;do python3 cpu.py "V33-$h" python3 "$BS_SESSION_TMP/plan.py" V33 "$h"; done
