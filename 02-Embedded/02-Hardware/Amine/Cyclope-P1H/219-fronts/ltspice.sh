set -eu
sed '1s/H174/H219 cuivre interne 35um/' Bus.cir > Bus219.cir
python3 ../174-horloge/lancer.py Bus219
