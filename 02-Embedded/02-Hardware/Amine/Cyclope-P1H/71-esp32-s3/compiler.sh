#!/bin/bash
set -euo pipefail
export TMPDIR="${XDG_CACHE_HOME:-$HOME/.cache}/cyclope-validation"
mkdir -p "$TMPDIR"
out=$(mktemp -d)
chmod 700 "$out"
echo "Répertoire de compilation $out"
ref=756007d9e6e87e9ba475547e8f61445663f08558
projet=02-Embedded/01-Software/ESP32Cam_Cyclope_III
src=esp32_s3_ai_camera_vv
git -C "$(git rev-parse --show-toplevel)" archive "$ref:$projet" "$src" toolchain.json |tar -x -C "$out"
fqbn=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["fqbn"])' "$out/toolchain.json")
test "$fqbn" = esp32:esp32:esp32s3:PSRAM=opi,FlashSize=16M
arduino-cli core list | grep '^esp32:esp32 ' |grep -F '4.0.0'
for n in 16 8;do
 target="${fqbn/16M/${n}M}"
 echo "$target"
 arduino-cli compile -b "$target" --jobs 2 --build-path "$out/b$n" "$out/$src"
 stat -c '%s octets' "$out/b$n/$src.ino.bin"
done
