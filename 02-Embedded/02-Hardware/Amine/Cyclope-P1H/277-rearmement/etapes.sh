set -eu
ulimit -c 0
python3 cpu.py compilerEtapes g++ -std=c++17 -Wall -Wextra -Werror -pedantic -fsanitize=undefined -fno-sanitize-recover=all -O2 sequence.cpp -o "$BS_SESSION_TMP/etapes"
python3 cpu.py etapes "$BS_SESSION_TMP/etapes" > "$BS_SESSION_TMP/Etapes.csv"
cp "$BS_SESSION_TMP/Etapes.csv" .
