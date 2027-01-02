set -eu
ulimit -c 0
python3 cpu.py compiler g++ -std=c++17 -Wall -Wextra -Werror -pedantic -fsanitize=undefined -fno-sanitize-recover=all -O2 calendrier.cpp -o "$BS_SESSION_TMP/essais"
python3 cpu.py essais "$BS_SESSION_TMP/essais" > "$BS_SESSION_TMP/Frontieres.csv"
cp "$BS_SESSION_TMP/Frontieres.csv" .
