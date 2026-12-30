set -eu
d=$(mktemp -d)
mkdir "$d/driver"
touch "$d/Arduino.h" "$d/driver/gpio.h"
g++ -std=c++17 -DCONFIG_IDF_TARGET_ESP32S3 -I"$d" -Wall -Wextra -Werror test.cpp -o "$d/protocole"
"$d/protocole"
echo "OK — démarrage, saisies invalides, quatre niveaux, expiration avec débordement, arrêt et sept défauts simulés"
