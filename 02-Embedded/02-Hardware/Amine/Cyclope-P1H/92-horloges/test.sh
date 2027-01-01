#!/bin/bash
set -eu
out=$(mktemp -d)
python3 ../91-force/table.py "$1" "$2" "$out/table.bin" > "$out/table.txt"
cmp ../91-force/table.txt "$out/table.txt"
python3 - "$out/table.bin" <<'PY'
import sys,struct
from pathlib import Path
regs=list(struct.iter_unpack("<HH",Path(sys.argv[1]).read_bytes()))
assert regs[65]==(0x3008,2) and all(r not in (0x3824,0x460c,0x303a,0x303b,0x303c,0x303d) for r,v in regs[:65])
PY
gcc -std=c11 -pedantic -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all essais.c -o "$out/test"
"$out/test" "$out/table.bin"
bash compilation.sh
