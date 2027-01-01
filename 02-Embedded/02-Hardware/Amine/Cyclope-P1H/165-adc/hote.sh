set -eu
bin=${BS_SESSION_TMP:?}/essai
python3 cpu.py compilation g++ -std=c++17 -Wall -Wextra -Werror -pedantic essais.cpp -o "$bin"
python3 cpu.py intervalles "$bin" > "$BS_SESSION_TMP/Fenetre.csv"
cp "$BS_SESSION_TMP/Fenetre.csv" .
