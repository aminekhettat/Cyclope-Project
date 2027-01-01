set -eu
export PCB="$BS_SESSION_TMP/pcb"
cp -r ../164-diodes/Renfort "$PCB"
for item in AL1:0.04 AL1:0.02 GND:0.14 GND:0.20 V33:0.11 V33:0.16 DOVDD:0.04 DOVDD:0.08 VSYS:0.04 VSYS:0.08 BAT:0.025 BAT:0.05 AL2:0.04 AVDD:0.04 DVDD:0.04 VIN_D:0.04 VRTC:0.04 LED_A:0.04 CHGLED:0.04 USB5:0.04 VBUS:0.04 LX1:0.0075 LX2:0.0075; do
 net=${item%:*}
 h=${item#*:}
 if [ ! -s "217-$net-$h.csv" ];then python3 cpu.py "$item" python3 extraire.py "$net" "$h";fi
done
