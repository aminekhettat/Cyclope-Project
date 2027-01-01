#!/bin/bash
set -eu
out=$(mktemp -d)
xtensa-esp32s3-elf-gcc @"$S3_LIBS/flags/c_flags" @"$S3_LIBS/flags/defines" \
 -iprefix "$S3_LIBS/include/" @"$S3_LIBS/flags/includes" -I"$S3_LIBS/qio_opi/include" \
 -Os -Werror -c xclk_s3.c -o "$out/xclk.o"
cat > "$out/api.c" <<'C'
#include "cible.h"
ov91_status init(const ov91_bus *b,const uint16_t (*t)[2],size_t n,unsigned f,profil92 p,bool auth){
 return init92(b,t,n,f,p,auth);
}
bool check(const ov91_bus *b,profil92 p,unsigned f,bool xga,bool clk){
 return confirmer92(b,p,f,xga,clk);
}
C
xtensa-esp32s3-elf-gcc -I. -Os -Wall -Werror -c "$out/api.c" -o "$out/api.o"
xtensa-esp32s3-elf-size "$out/xclk.o" "$out/api.o"|awk 'NR>1 {print $1,$2,$3,"octets text data bss"}'
