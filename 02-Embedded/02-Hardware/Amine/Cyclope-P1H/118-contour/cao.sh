set -eu
D="${1:-$HOME/Documents/Codex-Tour}"
for f in "$D/Cyclope-P1/Cyclope-P1.blend" "$D/Cyclope-RFQ/Integration.blend" ../77-acces/Acces.blend; do
 somme=$(sha256sum "$f")
 blender -b --factory-startup --disable-autoexec "$f" --python-exit-code 1 -P cao.py
 test "$(sha256sum "$f")" = "$somme"
done
