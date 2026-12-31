set -eu
d=$(mktemp -d)
g++ -std=c++17 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all test.cpp -o "$d/essai"
"$d/essai"
