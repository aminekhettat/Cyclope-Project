"""Comparer le DRC de la copie aux résultats H127. Aucun réseau ne doit régresser."""
from pathlib import Path
import csv,re
from collections import Counter
def table(file):
 return list(csv.reader(open(file),delimiter=';'))[1:]
def nets(p):
 return {a:(int(b),float(c),int(d)) for a,b,c,d in table(p)}
a=nets('../127-axp/Reseaux.csv');b=nets('Reseaux.csv')
assert set(a)==set(b)
assert all(b[n][0]<=a[n][0] for n in a)
assert [n for n in b if b[n][0]<a[n][0]]==["IO46_PD","PWROK","RESETB","SDA","TP1_RX"]
assert sum(t[0] for t in b.values())==26 and sum(t[2] for t in b.values())==259
assert Counter(re.findall(r'^\[(\w+)\]',Path('drc.rpt').read_text(),re.M))=={'unconnected_items':26}
assert 'ERC messages: 0  Errors 0  Warnings 0' in Path('erc.rpt').read_text()
assert 'Found 0 Footprint errors' in Path('drc.rpt').read_text()
assert len(table('Reperes.csv'))==166 and len(table('Achats.csv'))==50
assert sum(int(r[2]) for r in table('Achats.csv'))==135
assert min(float(r[-1]) for r in table('Jeux.csv'))>=.3
assert Path('Plan.html').read_text().count('class="stroked-text"')==166
with open('Evolution.csv','w') as stream:
 out=csv.writer(stream,delimiter=';',lineterminator='\n');out.writerow(['Signal','Ouverts H127','Ouverts H128','Pistes H127 mm','Pistes H128 mm','Vias H127','Vias H128'])
 for n in sorted(b):out.writerow([n,a[n][0],b[n][0],a[n][1],b[n][1],a[n][2],b[n][2]])
print('H128 · SDA, SCK, IO46_PD et TP1_RX continus, TP28 relié à PWROK et U97 à RESETB, aucune coupure supplémentaire, 26 connexions ouvertes. Fabrication bloquée.')
