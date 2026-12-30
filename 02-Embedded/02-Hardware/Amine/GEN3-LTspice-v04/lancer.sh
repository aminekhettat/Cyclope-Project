#!/bin/bash
set -eu
cd "$(dirname "$0")"
export WINEPREFIX="$HOME/.local/share/wine-ltspice"
rep=$(mktemp -d "$PWD/calculs/run-XXXXXX")
echo "$rep"
cp modeles/* "$rep/"
cd "$rep"
python3 ../../matrice.py
for nom in "$@"; do
 "$HOME/.local/bin/ltspice" -b "$nom.cir"
 grep -q 'Total elapsed time' "$nom.log"
done
