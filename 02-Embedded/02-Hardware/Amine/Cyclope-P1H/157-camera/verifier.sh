set -eu
bin=${BS_SESSION_TMP:?}/test
python3 cpu.py compilation g++ -Wall -Wextra -Werror -pedantic -std=c++17 tests.cpp -o "$bin"
python3 cpu.py sequence "$bin" > "$BS_SESSION_TMP/test.csv"
cp "$BS_SESSION_TMP/test.csv" Sequence.csv
