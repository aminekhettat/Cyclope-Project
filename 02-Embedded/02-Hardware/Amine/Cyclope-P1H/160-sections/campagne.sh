set -eu
: "${BS_SESSION_TMP:?Lancer sous jetable.py}"
python3 cpu.py sequence python3 sequence.py
python3 cpu.py centre python3 centre.py
python3 essais_complets.py
python3 cpu.py lecture python3 lecture.py
python3 cpu.py compilation g++ -Wall -Wextra -Werror -pedantic -std=c++17 observer.cpp -o "$BS_SESSION_TMP/observer"
python3 cpu.py relecture "$BS_SESSION_TMP/observer" < Sequence.csv > "$BS_SESSION_TMP/Relecture.csv"
cp "$BS_SESSION_TMP/Relecture.csv" Relecture.csv
