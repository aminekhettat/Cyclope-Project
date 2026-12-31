set -eu
tmp=$(mktemp -d)
trap 'rm -f "$tmp/test" "$tmp/bilan" "$tmp/tests"; rmdir "$tmp"' EXIT
gcc -std=c11 -Wall -Wextra -Werror -Wconversion -fsanitize=undefined -fno-sanitize-recover=all batterie.c test.c -o "$tmp/test"
"$tmp/test" > "$tmp/tests"
cmp "$tmp/tests" tests.txt
python3 controle.py > "$tmp/bilan"
cmp "$tmp/bilan" bilan.txt
python3 - <<'PY'
import csv
from collections import Counter
def read(n):
    with open(n) as f:return list(csv.DictReader(f,delimiter=';'))
b=read('nomenclature.csv')
h19=read('../19-monocarte/nomenclature.csv')
assert len(b)==19
assert {(i['Repère'],i['LCSC']) for i in b}=={(i['repère'],i['code']) for i in h19 if i['variante']=='B' and (i['origine'] in ('H11','H13-jauge') or i['repère'] in ('R12','R13'))}
assert sum(len(read(n+'H13.csv')) for n in ('bus','arret','fronts','vidange','pg'))==598
print('BOM identique au sous-ensemble H19 B, 598 simulations relues.')
PY
