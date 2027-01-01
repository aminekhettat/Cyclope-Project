#!/bin/bash
set -euo pipefail
D=${1:-$HOME/Documents/Codex-Tour}
for file in Cyclope-P1/Cyclope-P1.blend Cyclope-RFQ/Integration.blend;do
 hash=$(awk -v f="$file" '$2==f{print $1;exit}' ../01-faisabilite/sources.txt)
 test "$(sha256sum "$D/$file" |cut -d' ' -f1)" = "$hash"
 blender -b --factory-startup --disable-autoexec "$D/$file" --python-exit-code 1 -P cao.py -- "$(basename "$file" .blend).csv"
 test "$(sha256sum "$D/$file" |cut -d' ' -f1)" = "$hash"
done
cmp Cyclope-P1.csv Integration.csv
