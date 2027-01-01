set -eu
v="$TMPDIR/h123"
cp entree.py "$v/"
cd "$v"
export ORDER='USB5 VBUS VSYS GND BAT V33 AVDD'
export VIDEO='VSYNC HREF PCLK MCLK MCLK_ESP TS PWRON CC1 CC2'
export PARTIEL=1
i=0
for n in 'PWRON CC1 CC2 USB_DP USB_DM' 'PWRON CC1 CC2 USB_DP USB_DM TS' 'PWRON CC1 CC2 USB_DP' 'PWRON USB_DP USB_DM TS';do
 i=$((i+1));mkdir -p w$i
 (cd w$i;python3 ../entree.py $n < ../pmic/net > net;../neg/router 1 < net 2>log; echo "$n $(grep '^#' routes.txt|cut -d' ' -f2|xargs) $(tail -1 log)")
done
