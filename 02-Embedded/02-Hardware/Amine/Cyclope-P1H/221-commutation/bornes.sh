set -eu
python3 cpu.py plan python3 bornes.py plan > "$BS_SESSION_TMP/essais"
while read -r r s;do
 python3 cpu.py "seuil-$r-$s" python3 essai.py "$r" "$s"
done < "$BS_SESSION_TMP/essais"
python3 cpu.py verifier python3 bornes.py verification
