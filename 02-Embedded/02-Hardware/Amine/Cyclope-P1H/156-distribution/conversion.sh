set -eu
here=$PWD
dst=${BS_SESSION_TMP:?}
lib=../../Cyclope-P1F/Complement/TPS63802_TRANS.LIB
echo "451d9f1371068a6100666a1a80d32989ecd7073823b96e9a96cc998e4f9eb7df  $lib" | sha256sum -c -
if test -e conversion.log; then
  python3 depouiller.py conversion.log
  echo 'Journal local complet, aucun lancement.'
  exit 0
fi
if test -e Conversion.txt; then
  python3 depouiller.py Conversion.txt
  echo 'Archive complète, aucun lancement.'
  exit 0
fi
cp "$lib" conversion.cir "$dst/"
cd "$dst"
cpu=$(awk '/^Cpus_allowed_list:/{print $2}' /proc/self/status | cut -d, -f1 | cut -d- -f1)
nice -n 15 taskset -c "$cpu" ltspice -b conversion.cir
sed 's/\r$//;s/ *$//' conversion.log > "$here/conversion.log"
cd "$here"
python3 depouiller.py conversion.log
