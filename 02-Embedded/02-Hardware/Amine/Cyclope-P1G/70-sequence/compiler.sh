set -eu
arduino-cli core list | grep -E '^esp32:esp32[[:space:]]+4\.0\.0'
arduino-cli compile --jobs 2 --warnings all --fqbn esp32:esp32:esp32s3:PSRAM=opi,FlashSize=16M BancSequence
