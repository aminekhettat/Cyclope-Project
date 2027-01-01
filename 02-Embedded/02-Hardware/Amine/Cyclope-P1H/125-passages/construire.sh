set -eu
python3 -B placement.py
bash test.sh
python3 -B precis.py .56
bash check.sh
python3 -B reprise_texte.py
python3 -B permutation.py
python3 -B couches.py
bash check.sh
python3 -B bilan.py
python3 -B lire.py
python3 -B controle.py >verification.txt
python3 -B dimension.py
python3 -B plans.py
python3 -B vue.py
python3 -B plan.py
python3 -B valider.py
