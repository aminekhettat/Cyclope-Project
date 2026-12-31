set -eu
d=$1
python3 preparer.py "$d"
python3 base.py "$d" >"$d/input"
(cd "$d";./route41 dense 41 0 IVPCMAG 0 0123456789 2 3 8 1 4 "$2" <input;cp routes.txt ajouts;touch fixe)
python3 ../38-dvp/poser.py "$d"
