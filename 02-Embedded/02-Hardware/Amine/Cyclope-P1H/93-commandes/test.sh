#!/bin/bash
set -eu
out=$(mktemp -d)
test -n "$S3_LIBS"
xtensa-esp32s3-elf-ar p "$S3_LIBS/lib/libespressif__esp32-camera.a" sccb-ng.c.obj > "$out/native.o"
xtensa-esp32s3-elf-objdump -dr -j .text.SCCB_Init "$out/native.o" > "$out/asm"
grep -E "movi.n.*a8, 1$|s8i.*a8, a1, 60$|i2c_new_master_bus" "$out/asm" | tr -s "[:blank:]" " " |sed "s/ *$//"
xtensa-esp32s3-elf-gcc @"$S3_LIBS/flags/c_flags" @"$S3_LIBS/flags/defines" \
 -iprefix "$S3_LIBS/include/" @"$S3_LIBS/flags/includes" -I"$S3_LIBS/qio_opi/include" \
 -Os -Werror -c commandes.c -o "$out/commandes.o"
xtensa-esp32s3-elf-size "$out/commandes.o"|awk 'NR==2 {print $1,$2,$3,"octets text data bss"}'
mkdir -p "$out/driver" "$out/soc"
touch "$out/esp_camera.h" "$out/driver/gpio.h" "$out/driver/i2c_master.h" "$out/soc/gpio_sig_map.h" "$out/soc/io_mux_reg.h"
gcc -I"$out" -std=c11 -Wall -Wextra -Werror -pedantic -fsanitize=undefined essais.c -o "$out/test"
"$out/test"
