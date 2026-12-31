#!/bin/bash
set -eu
tmp=$(mktemp -d)
flags=(-std=c11 -Wall -Wextra -Werror -Os)
gcc "${flags[@]}" -fsanitize=undefined -fno-sanitize-recover=all usb_budget.c test_usb.c -o "$tmp/test_usb"
"$tmp/test_usb"
xtensa-esp32s3-elf-gcc "${flags[@]}" -c usb_budget.c -o "$tmp/budget.o"
xtensa-esp32s3-elf-gcc --version | head -1
xtensa-esp32s3-elf-size "$tmp/budget.o" |sed -E 's|/[^[:space:]]*/budget.o|budget.o|' |tail -1
