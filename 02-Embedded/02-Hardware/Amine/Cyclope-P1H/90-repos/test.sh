#!/bin/bash
set -eu
out=$(mktemp -d)
flags=(-std=c++14 -Wall -Wextra -Werror -pedantic)
g++ "${flags[@]}" -fsanitize=undefined -fno-sanitize-recover=all essais.cpp -o "$out/test"
"$out/test"
cat > "$out/api.cpp" <<'CPP'
#include "ov3660_repos.hpp"
struct Bus {
    bool pret();
    bool lire(uint16_t,uint8_t&);
    bool ecrire(uint16_t,uint8_t);
};
cyclope::Etat essai(Bus& b,cyclope::Accord a){return cyclope::repos(b,a);}
CPP
xtensa-esp32s3-elf-g++ "${flags[@]}" -I. -Os -fno-exceptions -fno-rtti -c "$out/api.cpp" -o "$out/api.o"
xtensa-esp32s3-elf-size "$out/api.o" | awk 'NR==2 {print $1,$2,$3,"octets text data bss"}'
if [[ -n "${S3_LIBS:-}" ]];then
    xtensa-esp32s3-elf-g++ @"$S3_LIBS/flags/cpp_flags" @"$S3_LIBS/flags/defines" \
      -iprefix "$S3_LIBS/include/" @"$S3_LIBS/flags/includes" -I"$S3_LIBS/qio_opi/include" \
      -Os -c rappel_s3.cpp -o "$out/rappel.o"
    xtensa-esp32s3-elf-size "$out/rappel.o" | awk 'NR==2 {print $1,$2,$3,"octets text data bss GPIO"}'
fi
mkdir -p "$out/driver"
cat > "$out/driver/gpio.h" <<'CPP'
using gpio_num_t=int;
enum {ESP_OK=0,GPIO_MODE_INPUT=1,GPIO_NUM_4=4,GPIO_NUM_5,GPIO_NUM_6,GPIO_NUM_7,
 GPIO_NUM_8,GPIO_NUM_9,GPIO_NUM_10,GPIO_NUM_15=15,GPIO_NUM_16,GPIO_NUM_17,GPIO_NUM_18};
int gpio_set_direction(int,int);
int gpio_pullup_dis(int);
int gpio_pulldown_en(int);
int gpio_pulldown_dis(int);
CPP
g++ "${flags[@]}" -I"$out" -fsanitize=undefined -fno-sanitize-recover=all essais_gpio.cpp -o "$out/gpio"
"$out/gpio"
echo 'GPIO, 2 succès, 6 refus et 66 erreurs simulées validés'
