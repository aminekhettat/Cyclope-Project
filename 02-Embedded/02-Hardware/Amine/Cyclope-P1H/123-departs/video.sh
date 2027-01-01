set -eu
cd "$TMPDIR/h123"
export ORDER='USB5 VBUS VSYS GND BAT V33 AVDD'
export PARTIEL=1
i=0
for VIDEO in 'D0 D1 D2 D3 D4 D5 D6 D7 PCLK A_D0 A_D3 A_D1 A_D2' 'A_D0 A_D3 A_D1 A_D2 A_D4 A_D5 A_D6 A_D7 A_PCLK' 'A_D2 A_D1 A_D3 A_D0 A_D4 A_D5 A_D6 A_D7' 'A_D0 A_D1 A_D2 A_D3 A_D4 A_D5 A_D6 A_D7' ;do
 i=$((i+1))
 for f in second d4/entree d8/entree;do
  mkdir -p t$i-$f
  (cd t$i-$f; VIDEO="$VIDEO" "$TMPDIR/h123/rapide" 1 < "$TMPDIR/h123/$f" 2>log; echo "$i $f $(grep '^#' routes.txt|cut -d' ' -f2|xargs) $(tail -1 log)")
 done
done
