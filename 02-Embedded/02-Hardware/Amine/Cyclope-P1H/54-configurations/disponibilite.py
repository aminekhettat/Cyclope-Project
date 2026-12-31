import csv,collections
from decimal import Decimal
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
a=read('projection.csv')
c=read('catalogue.csv')
assert len(a)==len({r['Repère'] for r in a})==105
assert collections.Counter((r['Code'],r['MPN']) for r in a)=={(r['code'],r['attendu']):int(r['unite_comparee']) for r in c}
ok=[r for r in c if r['attendu']==r['lu'] and r['etat']=='InStock']
print('Nombre de références vérifiées et indiquées en stock',len(ok),'sur',len(c))
print('Pièces correspondantes',sum(int(r['unite_comparee']) for r in ok),'sur',len(a))
if len(ok)==len(c):
 print('USD hors assemblage',*[sum(int(r['unite_comparee'])*Decimal(r[key]) for r in c) for key in ('min_USD','max_USD')])
for r in c:
 if r not in ok:print(r['code'],r['attendu'],r['lu'],r['etat'])
