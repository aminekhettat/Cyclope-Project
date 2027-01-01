set -eu
python3 -B modifications.py
python3 -B cuivre.py
bash check.sh
bash comparer.sh
for test in bilan controle percages jeux plans valider154 lire vue plan tester_plan led;do python3 -B "$test.py";done
ltspice -b ledH154.cir
python3 -B depouiller.py
