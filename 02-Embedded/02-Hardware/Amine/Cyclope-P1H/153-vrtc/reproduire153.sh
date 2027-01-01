set -eu
python3 -B modifications.py
python3 -B cuivre.py
bash check.sh
bash comparer.sh
for test in bilan controle percages plans valider153;do python3 -B "$test.py";done
