set -eu
python3 cpu.py compiler g++ -std=c++17 -Wall -Wextra -Werror -pedantic -fsanitize=undefined -fno-sanitize-recover=all -O2 cadence.cpp -o "$BS_SESSION_TMP/cadence"
python3 cpu.py cadence "$BS_SESSION_TMP/cadence" < ../78-autonomie/images.csv > "$BS_SESSION_TMP/Cadence.csv"
cp "$BS_SESSION_TMP/Cadence.csv" .
