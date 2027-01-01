set -eu
for n in 155 159;do
 if [ "$n" = 155 ];then path=../155-serigraphie/KiCad;else path=../159-passage/Passage;fi
 cp -r "$path" "$BS_SESSION_TMP/$n"
 H=0.02 BOARD="$BS_SESSION_TMP/$n/Cyclope.kicad_pcb" python3 cpu.py "temoin-$n" python3 ../156-distribution/cuivre4.py "$n-AL1.csv" AL1
done
python3 cpu.py comparer python3 comparer.py
