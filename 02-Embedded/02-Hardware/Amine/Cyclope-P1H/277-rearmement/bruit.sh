set -eu
ulimit -c 0
python3 cpu.py compilation g++ -std=c++17 -Wall -Wextra -Werror -pedantic -fsanitize=undefined -fno-sanitize-recover=all -O2 bruit.cpp -o "$BS_SESSION_TMP/bruit"
python3 cpu.py bruit "$BS_SESSION_TMP/bruit" > "$BS_SESSION_TMP/Bruit.csv"
cp "$BS_SESSION_TMP/Bruit.csv" .
