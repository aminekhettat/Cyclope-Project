set -eu
v="$TMPDIR/h123"
cp synchro.py octet.py nappe.py eventail.py "$v/"
export ORDER='USB5 VBUS VSYS GND BAT V33 AVDD'
export VIDEO='VSYNC HREF PCLK MCLK MCLK_ESP'
(cd "$v"
python3 eventail.py < second > fixe
python3 nappe.py < fixe > avecBus
python3 synchro.py < avecBus > impose
python3 octet.py < impose > video
./syncrouter 1 <video 2>journal
cat sorties entrees sync bits routes.txt) > pistes.txt
python3 -B cuivre.py
bash check.sh
python3 -B bilan.py
