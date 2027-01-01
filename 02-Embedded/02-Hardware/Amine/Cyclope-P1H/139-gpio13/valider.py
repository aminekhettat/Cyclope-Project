"""Comparer le DRC de la copie aux résultats H138. Aucun réseau ne doit régresser."""
from pathlib import Path
import csv,re
from collections import Counter
def table(file):
 return list(csv.reader(open(file),delimiter=';'))[1:]
def nets(p):
 return {a:(int(b),float(c),int(d)) for a,b,c,d in table(p)}
a=nets('../138-sccb/Reseaux.csv');b=nets('Reseaux.csv')
assert set(a)==set(b)
assert all(b[n][0]<=a[n][0] for n in a)
assert [n for n in b if b[n][0]<a[n][0]]==["GPIO13"]
assert sum(t[0] for t in b.values())==12 and sum(t[2] for t in b.values())==296
assert Counter(re.findall(r'^\[(\w+)\]',Path('drc.rpt').read_text(),re.M))=={'unconnected_items':12}
assert 'ERC messages: 0  Errors 0  Warnings 0' in Path('erc.rpt').read_text()
assert 'Found 0 Footprint errors' in Path('drc.rpt').read_text()
assert len(table('Reperes.csv'))==166 and len(table('Achats.csv'))==50
assert sum(int(r[2]) for r in table('Achats.csv'))==135
assert min(float(r[-1]) for r in table('Jeux.csv'))>=.3
assert Path('Plan.html').read_text().count('class="stroked-text"')==166
with open('Evolution.csv','w') as stream:
 out=csv.writer(stream,delimiter=';',lineterminator='\n');out.writerow(['Signal','Ouverts H138','Ouverts H139','Pistes H138 mm','Pistes H139 mm','Vias H138','Vias H139'])
 for n in sorted(b):out.writerow([n,a[n][0],b[n][0],a[n][1],b[n][1],a[n][2],b[n][2]])
assert b["AL1"][0]==0 and len(table("AL1.csv"))==6
vias=table("Percages.csv")
assert len(vias)==296 and min(float(p[5]) for p in vias)>0
assert len(table('Mesure.csv'))==12
assert b["AL2"][0]==0 and len(table("AL2.csv"))==6 and len(table("MesureAL2.csv"))==12
assert len(table("Commandes.csv"))==12 and b["EN_CORE"][0]==0
assert {(float(t[0]),float(t[1])) for t in table("ViasV33.csv") if t[2]=="0.18" and t[-1]=="0"}=={(79.75,80.45),(84.,82.)}
assert len([t for t in table("ViasV33.csv") if t[2]=="0.18"])==27 and b["V33"][0]==0
assert {"V V33 150 380","V V33 179 395","T V33 1 179 377 153 377 180","T V33 1 153 377 150 380 180","T V33 1 179 377 179 395 180"}<=set(Path("pistes.txt").read_text().splitlines())
assert len(table("Voisinage.csv"))==56 and all(b[n][0]==0 for n in ("REQ_A","REQ_D","REQ_IO","ESP_EN"))
assert len(table("Couplage.csv"))==48 and b["EN_A"][0]==0
assert len(table("Reset.csv"))==24 and b["RESETB"]==(0,71.259,14)
assert len(table("Veille.csv"))==24 and b["PWDN"]==(0,67.102,7)
assert sum(int(t[-1]) for t in table("ViasV33.csv") if t[2]=="0.3")>=21
assert b["SIO_C"]==(0,28.854,3) and b["SIO_D"][0]==0
assert b["GPIO13"]==(0,29.509,2) and b["GATE_PWDN"][0]==0
assert Path("Jeux.csv").read_bytes()==Path("../138-sccb/Jeux.csv").read_bytes()
assert Path("Video.csv").read_bytes()==Path("../138-sccb/Video.csv").read_bytes()
assert len(table("SCCB.csv"))==24 and len(table("Charge.csv"))==9
print('H139 · GPIO13 raccordé, aucune nouvelle coupure, 12 connexions ouvertes. Fabrication bloquée.')
