set -eu
dest=$1
mkdir -p "$dest"
g++ -std=c++20 -O3 chemins.cpp -o "$dest/route30"
for a in base fin; do
 d="$dest/$a";mkdir -p "$d"
 python3 preparer.py "$d/KiCad" "$a"
 python3 extraire.py "$d/KiCad" > "$d/input"
 (cd "$d"; ../route30 "$a" 41 < input)
 python3 poser.py "$d"
done
