set -eu
D="${1:-$HOME/Documents/Codex-Tour}"
for file in Cyclope-P1/Cyclope-P1.blend Cyclope-RFQ/Integration.blend; do
 (cd "$D";sha256sum "$file")
 blender -b --factory-startup --disable-autoexec "$D/$file" --python-exit-code 1 -P mesurer.py -- "$(basename "$file" .blend).csv" >&2
 (cd "$D";sha256sum "$file")
done
