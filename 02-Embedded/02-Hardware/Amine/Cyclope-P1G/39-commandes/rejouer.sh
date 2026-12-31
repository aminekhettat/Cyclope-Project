set -eu
d=$1
(cd ../38-dvp;bash preparer.sh "$d" .40)
bash compiler.sh "$d"
sed -i -E '/^[TV] PCLK /d' "$d/fixe"
sed -i -E '/^[TV] PCLK /d;/^L (VSYNC|HREF) /d' "$d/input"
python3 manuel.py "$d"
(cd "$d";./route39 dense 41 0 IVPCMAG 0 0123456789 2 3 8 1 4 'CPWDN CRST RESET_ESP PWDN SIO_D OE_N CSDA CSCL SIO_C' <input;cat guides routes.txt >ajouts;cat fixe ajouts >routes.txt)
python3 ../38-dvp/poser.py "$d"
cmp "$d/routes.txt" Synchro.txt
