#!/bin/bash
set -eu
d=$(mktemp -d)
cp -a ../../Cyclope-P1E/Dossier "$d/E"
cp -a ../../Cyclope-P1G/90-fronts/KiCad "$d/G"
kicad-cli version
for root in E/P1A G/Marge/Principal G/Protege; do
 n=$(basename "$root")
 for test in erc drc;do
 if [ "$test" = erc ];then
 args=(sch erc "$d/$root.kicad_sch")
 else
 args=(pcb drc --all-track-errors --schematic-parity "$d/$root.kicad_pcb")
 fi
 ret=0
 kicad-cli "${args[@]}" --exit-code-violations -o "$d/$test.rpt" >"$d/cli" || ret=$?
 case $ret in 0|5) ;; *) exit "$ret";; esac
 sed "s|$d/||g" "$d/$test.rpt" > "$n-$test.rpt"
 echo "$n $test code $ret"
 done
done
