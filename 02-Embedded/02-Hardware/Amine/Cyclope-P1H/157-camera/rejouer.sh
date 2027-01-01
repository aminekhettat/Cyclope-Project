# Depuis 157-camera sous jetable.py. Utiliser une copie neuve du dépôt pour régénérer les données.
set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python3 lancer.py
python3 cpu.py lecture python3 lecture.py
bash verifier.sh
python3 cpu.py fenetre python3 fenetre.py
for test in carte erc reference essai 1016 110
do
 python3 cpu.py "cuivre-$test" python3 cuivre.py "$test"
done
python3 extraction.py
python3 cpu.py comparaison python3 comparer.py
python3 lancer.py elargi
python3 cpu.py lecture-bis python3 lecture.py elargi
python3 cpu.py fenetre-bis python3 fenetre.py elargi
python3 cpu.py cadence python3 cadence.py
