"""Comparer le DRC de la copie aux résultats H132. Aucun réseau ne doit régresser."""
from pathlib import Path
import csv,re
from collections import Counter
def table(file):
 return list(csv.reader(open(file),delimiter=';'))[1:]
def nets(p):
 return {a:(int(b),float(c),int(d)) for a,b,c,d in table(p)}
a=nets('../132-reqa/Reseaux.csv');b=nets('Reseaux.csv')
assert set(a)==set(b)
assert all(b[n][0]<=a[n][0] for n in a)
assert [n for n in b if b[n][0]<a[n][0]]==["EN_A"]
assert sum(t[0] for t in b.values())==18 and sum(t[2] for t in b.values())==274
assert Counter(re.findall(r'^\[(\w+)\]',Path('drc.rpt').read_text(),re.M))=={'unconnected_items':18}
assert 'ERC messages: 0  Errors 0  Warnings 0' in Path('erc.rpt').read_text()
assert 'Found 0 Footprint errors' in Path('drc.rpt').read_text()
assert len(table('Reperes.csv'))==166 and len(table('Achats.csv'))==50
assert sum(int(r[2]) for r in table('Achats.csv'))==135
assert min(float(r[-1]) for r in table('Jeux.csv'))>=.3
assert Path('Plan.html').read_text().count('class="stroked-text"')==166
with open('Evolution.csv','w') as stream:
 out=csv.writer(stream,delimiter=';',lineterminator='\n');out.writerow(['Signal','Ouverts H132','Ouverts H133','Pistes H132 mm','Pistes H133 mm','Vias H132','Vias H133'])
 for n in sorted(b):out.writerow([n,a[n][0],b[n][0],a[n][1],b[n][1],a[n][2],b[n][2]])
assert b["AL1"][0]==0 and len(table("AL1.csv"))==6
vias=table("Percages.csv")
assert len(vias)==274 and min(float(p[5]) for p in vias)>0
assert len(table('Mesure.csv'))==12
assert b["AL2"][0]==0 and len(table("AL2.csv"))==6 and len(table("MesureAL2.csv"))==12
assert len(table("Commandes.csv"))==12 and b["EN_CORE"][0]==0
assert sum(int(t[-1]) for t in table("ViasV33.csv") if t[2]=="0.18")==27
assert len(table("Voisinage.csv"))==12 and all(b[n][0]==0 for n in ("REQ_A","REQ_D","REQ_IO","ESP_EN"))
assert len(table("Couplage.csv"))==48 and b["EN_A"][0]==0
print('H133 · EN_A raccordé aux deux pastilles, aucune nouvelle coupure, 18 connexions ouvertes. Fabrication bloquée.')
