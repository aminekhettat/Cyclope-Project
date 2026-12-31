set -eu
D="${1:-$HOME/Documents/Codex-Tour}"
for file in Cyclope-P1/Cyclope-P1.blend Cyclope-RFQ/Integration.blend; do
  (cd "$D"; sha256sum -c "$OLDPWD/../01-faisabilite/sources.txt")
  blender -b --factory-startup --disable-autoexec "$D/$file" --python-exit-code 1 -P ajuster.py
done
(cd "$D"; sha256sum -c "$OLDPWD/../01-faisabilite/sources.txt")
cmp Cyclope-P1.csv Integration.csv
