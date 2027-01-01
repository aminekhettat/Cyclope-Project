set -eu
for net in AL1 AL2 DOVDD AVDD VIN_D DVDD VRTC CHGLED BAT V33 GND;do
 if [ ! -e "$net.csv" ];then python3 cpu.py "167-$net" python3 resistance.py "$net";fi
done
