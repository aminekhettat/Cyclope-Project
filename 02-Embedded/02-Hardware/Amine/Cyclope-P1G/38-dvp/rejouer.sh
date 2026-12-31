set -eu
d=$1
bash preparer.sh "$d" .40
g++ -std=c++20 -O3 chemins.cpp -o "$d/route38"
(cd "$d"; ./route38 dense 41 0 IVPCMAG 0 0123456789 2 3 8 1 4 <input;cat guides routes.txt >ajouts;cat fixe ajouts > routes.txt)
python3 poser.py "$d"
