"""Comparer le DRC de la copie aux résultats H125. Aucun réseau ne doit régresser."""
from pathlib import Path
import csv,re
from collections import Counter
def table(file):
 return list(csv.reader(open(file),delimiter=';'))[1:]
def nets(p):
 return {a:(int(b),float(c),int(d)) for a,b,c,d in table(p)}
a=nets('../125-passages/Reseaux.csv');b=nets('Reseaux.csv')
assert set(a)==set(b)
assert all(b[n][0]<=a[n][0] for n in a)
assert [n for n in b if b[n][0]<a[n][0]]==["ADC_A","AL2","CT1","DOVDD","LED_A","REQ_D"]
assert sum(t[0] for t in b.values())==36 and sum(t[2] for t in b.values())==248
assert Counter(re.findall(r'^\[(\w+)\]',Path('drc.rpt').read_text(),re.M))=={'unconnected_items':36}
assert 'ERC messages: 0  Errors 0  Warnings 0' in Path('erc.rpt').read_text()
assert 'Found 0 Footprint errors' in Path('drc.rpt').read_text()
assert len(table('Reperes.csv'))==166 and len(table('Achats.csv'))==50
assert sum(int(r[2]) for r in table('Achats.csv'))==135
assert min(float(r[-1]) for r in table('Jeux.csv'))>=.3
assert Path('Plan.html').read_text().count('class="stroked-text"')==166
with open('Evolution.csv','w') as stream:
 out=csv.writer(stream,delimiter=';',lineterminator='\n');out.writerow(['Signal','Ouverts H125','Ouverts H126','Pistes H125 mm','Pistes H126 mm','Vias H125','Vias H126'])
 for n in sorted(b):out.writerow([n,a[n][0],b[n][0],a[n][1],b[n][1],a[n][2],b[n][2]])
print('H126 · ADC_A, CT1 et LED_A fermés, AL2, DOVDD et REQ_D avancés, aucune coupure supplémentaire, 36 connexions ouvertes. Fabrication bloquée.')
