set -eu
v="$TMPDIR/h123"
cp entree.py "$v/"
cd "$v"
export ORDER='USB5 VBUS VSYS GND BAT V33 AVDD'
export VIDEO='VSYNC HREF PCLK MCLK MCLK_ESP CC1 CC2 PWRON TS'
export PARTIEL=1
i=0
for n in 'PWRON USB_DM' 'PWRON USB_DM CC1' 'PWRON USB_DM CC2' 'PWRON USB_DM CC1 CC2' 'PWRON CC1 CC2';do
 i=$((i+1));mkdir -p u$i
 (cd u$i;python3 ../entree.py $n < ../pmic/net > net;../neg/router 1 < net 2>log; echo "$n $(grep '^#' routes.txt|cut -d' ' -f2|xargs) $(tail -1 log)")
done
