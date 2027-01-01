set -eu
if [ "$#" -eq 0 ];then set -- essais cycles;fi
for test in "$@";do
 bin="$BS_SESSION_TMP/$test"
 python3 cpu.py "compiler-$test" g++ -std=c++17 -Wall -Wextra -Werror -pedantic -fsanitize=undefined -fno-sanitize-recover=all "$test.cpp" -o "$bin"
 python3 cpu.py "$test" "$bin" > "$bin.csv"
 cp "$bin.csv" "$test.csv"
done
