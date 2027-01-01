set -eu
v="$TMPDIR/h123"
mkdir -p "$v/pmic"
cp entree.py references.py "$v/pmic/"
export ORDER='USB5 VBUS VSYS GND BAT V33 AVDD'
export VIDEO='VSYNC HREF PCLK MCLK MCLK_ESP TS PWRON CC1 CC2'
(cd "$v/pmic";python3 references.py 7 < ../video > net
 python3 entree.py PWRON CC1 CC2 USB_DP USB_DM <net > final
 ../neg/router "${1:-1}" <final 2>log
 grep -v '^T BAT ' refs > fixes
 cat ../sorties ../entrees ../sync ../bits fixes routes.txt > initial)
python3 -B largeur.py "$v/pmic/initial" "$v/second"
python3 -B cuivre.py
python3 -B marquage.py
bash check.sh
python3 -B bilan.py
python3 -B dimension.py
