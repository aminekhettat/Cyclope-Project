set -eu
d=$1
python3 extraire.py "$d/KiCad" >"$d/input"
sed -i '/^L PCLK /d;/^L VSYNC /d' "$d/input"
(cd "$d";./route40 dense 41 0 IVPCMAG 0 0123456789 2 3 8 1 4 "$2" <input;cat "$OLDPWD/guides.txt" routes.txt >ajouts;touch fixe)
python3 ../38-dvp/poser.py "$d"
