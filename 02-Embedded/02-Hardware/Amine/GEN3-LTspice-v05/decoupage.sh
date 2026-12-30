set -eu
bash lancer.sh Decoupage > calculs/dossier-ti.txt
rep=$(head -1 calculs/dossier-ti.txt)
python3 extraire.py "$rep/Decoupage.log"
python3 verifier.py "$rep/Decoupage.raw"
