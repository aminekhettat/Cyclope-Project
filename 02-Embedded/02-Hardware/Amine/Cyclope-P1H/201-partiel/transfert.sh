set -eu
# Même méthode que H194, nouveau cuivre DVDD. Les deux autres réseaux restent inchangés.
test -f Surfaces.csv
python3 cpu.py controle python3 controle.py
sed -e 's|../182-couloir/Couloir|Partiel|' -e "s/open(net+'-'/open('Ports-'+net+'-'/" ../194-reservoir/extraire.py > "$BS_SESSION_TMP/ports201.py"
for h in 0.04 0.02;do
 python3 cpu.py "ports-$h" python3 "$BS_SESSION_TMP/ports201.py" DVDD "$h"
done
sed "s|with open(f'{net}-{pas}.csv')|with open(('Ports-' if net=='DVDD' else '../194-reservoir/')+f'{net}-{pas}.csv')|" ../194-reservoir/charge.py > "$BS_SESSION_TMP/charge201.py"
python3 cpu.py defaut python3 "$BS_SESSION_TMP/charge201.py"
python3 cpu.py analyse python3 bilan.py
