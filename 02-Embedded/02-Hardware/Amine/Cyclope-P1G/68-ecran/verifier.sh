#!/bin/bash
set -eu
for f in ../64-reprise/KiCad/Reserve/Principal ../67-plages/KiCad/Protege ../67-plages/Sonde/KiCad/Sonde ../21-humidite/KiCad/Limite/Touches; do
 echo "$f"
 kicad-cli sch erc --exit-code-violations -o "${f##*/}-erc.rpt" "$f.kicad_sch"
 kicad-cli pcb drc --exit-code-violations --all-track-errors --schematic-parity -o "${f##*/}-drc.rpt" "$f.kicad_pcb"
done
