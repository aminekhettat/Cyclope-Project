set -eu
python3 cpu.py compiler g++ -std=c++17 -Wall -Wextra -Werror -pedantic -fsanitize=undefined -fno-sanitize-recover=all -O2 essais.cpp -o "$BS_SESSION_TMP/essais"
python3 cpu.py tester "$BS_SESSION_TMP/essais" < ../208-rebond/Rearmement.csv > "$BS_SESSION_TMP/Observations.csv"
cp "$BS_SESSION_TMP/Observations.csv" .
