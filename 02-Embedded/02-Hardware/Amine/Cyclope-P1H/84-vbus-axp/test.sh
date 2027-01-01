#!/bin/bash
set -eu
out=$(mktemp -d)
flags=(-std=c++14 -Wall -Wextra -Werror -pedantic)
g++ "${flags[@]}" -fsanitize=undefined -fno-sanitize-recover=all essais.cpp -o "$out/test"
"$out/test"
printf '#include "axp_observation.hpp"\ncyclope::Observation decode(const cyclope::Snapshot& s){return cyclope::observe(s);}\n' > "$out/api.cpp"
xtensa-esp32s3-elf-g++ "${flags[@]}" -I. -Os -fno-exceptions -fno-rtti -c "$out/api.cpp" -o "$out/api.o"
xtensa-esp32s3-elf-size "$out/api.o" | awk 'NR==2 {print $1,$2,$3,"octets text data bss"}'
