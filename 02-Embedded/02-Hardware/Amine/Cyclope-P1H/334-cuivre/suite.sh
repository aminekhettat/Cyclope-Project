set -eu
export PCB="$BS_SESSION_TMP/pcb"
cp -r ../333-angle/Correction "$PCB"
for p in J P; do
 for item in BAT:0.025 VSYS:0.04 V33:0.11 GND:0.14 AL1:0.02 DOVDD:0.04 LX1:0.0075 LX2:0.0075 USB5:0.04 VBUS:0.04 AL2:0.04 AVDD:0.04 DVDD:0.04 VIN_D:0.04 VRTC:0.04 LED_A:0.04 CHGLED:0.04 BAT:0.05 VSYS:0.08 V33:0.16 GND:0.20 AL1:0.04 DOVDD:0.08; do
  net=${item%:*}
  h=${item#*:}
  if [ ! -s "$p-$net-$h-Z.csv" ];then python3 cpu.py "$p-$item" python3 extraction.py "$p" "$net" "$h"; fi
 done
done
