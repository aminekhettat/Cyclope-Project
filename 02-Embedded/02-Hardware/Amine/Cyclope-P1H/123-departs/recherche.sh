set -eu
v="$TMPDIR/h123"
cp echapper.py "$v/"
cd "$v"
for n in 4 8;do
 mkdir -p d$n
 (cd d$n;python3 ../echapper.py "$n" < ../second > entree
 ORDER="USB5 VBUS VSYS GND BAT V33 AVDD" ../router 1 < entree 2>journal
 cat fixes routes.txt > pistes.txt
 tail -1 journal;grep '^#' routes.txt|head -13)
done
