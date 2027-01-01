set -eu
python3 cpu.py compiler g++ -std=c++17 -Wall -Wextra -Werror -pedantic -fsanitize=undefined -fno-sanitize-recover=all -O2 essais.cpp -o "$BS_SESSION_TMP/essais"
python3 cpu.py essais "$BS_SESSION_TMP/essais" > "$BS_SESSION_TMP/Continuite.csv"
cp "$BS_SESSION_TMP/Continuite.csv" .
python3 cpu.py bilan python3 bilan.py
