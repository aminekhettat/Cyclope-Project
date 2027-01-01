#!/bin/bash
set -eu
out=$(mktemp -d)
python3 table.py "$1" "$2" "$out/table.bin" > "$out/table.txt"
cmp table.txt "$out/table.txt"
gcc -std=c11 -pedantic -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all essais.c -o "$out/test"
"$out/test" "$out/table.bin"
cat > "$out/api.c" <<'C'
#include "force.h"
ov91_status init(const ov91_bus *b,const uint16_t (*t)[2],size_t n,unsigned f,bool auth){
 return ov91_start(b,t,n,f,auth);
}
C
xtensa-esp32s3-elf-gcc -std=c11 -I. -Wall -Werror -Os -c "$out/api.c" -o "$out/api.o"
xtensa-esp32s3-elf-size "$out/api.o" | awk 'NR==2 {print $1,$2,$3,"octets text data bss"}'
