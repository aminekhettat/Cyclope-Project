set -eu
d=$(mktemp -d)
g++ -std=c++17 -Wall -Wextra -Werror -fsanitize=address,undefined -O1 -o "$d/test" test.cpp
"$d/test" >traces.csv
python3 modele.py
