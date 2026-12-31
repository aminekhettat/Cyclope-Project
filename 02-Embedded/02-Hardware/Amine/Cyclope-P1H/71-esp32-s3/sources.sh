#!/bin/bash
set -eu
dest=$1
mkdir -p "$dest"
cd "$dest"
for p in esp32-s3-pico-1 esp32-s3 esp32-s3-mini-1_mini-1u;do
 curl -fsSL "https://documentation.espressif.com/${p}_datasheet_en.pdf" -o "$p.pdf"
 pdftotext -layout "$p.pdf" "$p.txt"
done
curl -fsSL https://www.johansontechnology.com/docs/3791/Antenna-2450AT18D0100001E-Rev5.0.pdf -o rf.pdf
curl -fsSL https://raw.githubusercontent.com/espressif/esp-idf/v5.4.2/components/partition_table/gen_esp32part.py -o gen_esp32part.py
