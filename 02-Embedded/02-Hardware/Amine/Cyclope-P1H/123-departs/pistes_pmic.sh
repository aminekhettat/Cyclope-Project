set -eu
v="$TMPDIR/h123"
cp references.py "$v/"
cd "$v"
for i in 7 5;do
 mkdir -p pm$i
 (cd pm$i;python3 ../references.py "$i" < ../video > net
 for ORDER in 'USB5 VBUS VSYS GND BAT V33 AVDD' 'USB5 VBUS BAT VSYS GND V33 AVDD' 'USB5 VBUS GND VSYS BAT V33 AVDD';do
 POWER=1 ORDER="$ORDER" ../syncrouter 1 <net 2>log; echo "$i $ORDER";grep '^#' routes.txt||true
 done)
done
