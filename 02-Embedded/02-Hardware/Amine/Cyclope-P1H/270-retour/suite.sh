set -eu
export PYTHONPATH="$PWD:$PYTHONPATH"
python3 cpu.py resistances python3 corriger.py
python3 cpu.py fronts python3 impulsions.py
for nom in comparer enveloppe synthese; do
 python3 cpu.py "$nom" python3 -c "exec(open('../247-dephasage/$nom.py').read())"
done
