"""Comparer le DRC de la copie aux résultats H146. Aucun réseau ne doit régresser."""
from pathlib import Path
import csv,re
from collections import Counter
def table(file):
 return list(csv.reader(open(file),delimiter=';'))[1:]
def nets(p):
 return {a:(int(b),float(c),int(d)) for a,b,c,d in table(p)}
a=nets('../146-pwrok/Reseaux.csv');b=nets('Reseaux.csv')
assert set(a)==set(b)
assert all(b[n][0]<=a[n][0] for n in a)
assert [n for n in b if b[n][0]<a[n][0]]==["ARM_N"]
assert sum(t[0] for t in b.values())==4 and sum(t[2] for t in b.values())==320
assert Counter(re.findall(r'^\[(\w+)\]',Path('drc.rpt').read_text(),re.M))=={'unconnected_items':4}
assert 'ERC messages: 0  Errors 0  Warnings 0' in Path('erc.rpt').read_text()
assert 'Found 0 Footprint errors' in Path('drc.rpt').read_text()
assert len(table('Reperes.csv'))==166 and len(table('Achats.csv'))==50
assert sum(int(r[2]) for r in table('Achats.csv'))==135
assert min(float(r[-1]) for r in table('Jeux.csv'))>=.3
assert Path('Plan.html').read_text().count('class="stroked-text"')==166
with open('Evolution.csv','w') as stream:
 out=csv.writer(stream,delimiter=';',lineterminator='\n');out.writerow(['Signal','Ouverts H146','Ouverts H147','Pistes H146 mm','Pistes H147 mm','Vias H146','Vias H147'])
 for n in sorted(b):out.writerow([n,a[n][0],b[n][0],a[n][1],b[n][1],a[n][2],b[n][2]])
assert b["AL1"][0]==0 and len(table("AL1.csv"))==6
vias=table("Percages.csv")
assert len(vias)==320 and min(float(p[5]) for p in vias)>0
assert len(table('Mesure.csv'))==12
assert b["AL2"][0]==0 and len(table("AL2.csv"))==6 and len(table("MesureAL2.csv"))==12
assert len(table("Commandes.csv"))==12 and b["EN_CORE"][0]==0
assert {(float(t[0]),float(t[1])) for t in table("ViasV33.csv") if t[2]=="0.18" and t[-1]=="0"}=={(79.75,80.45),(84.,82.)}
assert len([t for t in table("ViasV33.csv") if t[2]=="0.18"])==28 and b["V33"][0]==0
assert {"V V33 150 380","V V33 179 395","T V33 1 179 377 153 377 180","T V33 1 153 377 150 380 180","T V33 1 179 377 179 395 180"}<=set(Path("pistes.txt").read_text().splitlines())
assert len(table("Voisinage.csv"))==135 and all(b[n][0]==0 for n in ("REQ_A","REQ_D","REQ_IO","ESP_EN"))
assert len(table("Couplage.csv"))==48 and b["EN_A"][0]==0
assert len(table("Reset.csv"))==24 and b["RESETB"]==(0,71.177,14)
assert len(table("Veille.csv"))==24 and b["PWDN"]==(0,67.102,7)
assert sum(int(t[-1]) for t in table("ViasV33.csv") if t[2]=="0.3")>=22
assert b["SIO_C"]==(0,29.331,3) and b["SIO_D"][0]==0
assert b["GPIO13"]==(0,29.509,2) and b["GATE_PWDN"][0]==0
assert b["GPIO12"]==(1,21.234,2) and len(table("Liaisons.csv"))==17
assert b["ARM38"]==(0,70.897,4)
assert all(float(r[-1])>=0.55 for r in table('Jeux.csv') if r[1]=='TP21') and b['CHGLED']==(1,3.599,1)
assert len(table('AccesTP.csv'))==30 and all(min(float(r[3]),float(r[5]))>0 for r in table('AccesTP.csv'))
assert [l for l in Path('pistes.txt').read_text().splitlines() if l.startswith('T ARM38 3 ')]==[l for l in Path('../146-pwrok/pistes.txt').read_text().splitlines() if l.startswith('T ARM38 3 ')]
video=table("Video.csv");prev=table("../146-pwrok/Video.csv")
assert video==prev
assert len(video)==len(prev)==11 and all(b[n][0]==0 for r in video for n in (r[0],"A_"+r[0]))
assert b["RUN"]==(0,86.566,9) and b["GND"][2]==69
assert b["CLR2_N"][0]==0 and b["CLR2_N"][2]==6 and b["SCK"][0]==b["SDA"][0]==b["PG_MR"][0]==0
assert len(table("TransitoiresMR.csv"))==24
assert len(table("TransitoiresARM.csv"))==24
assert len(table("Branche.csv"))==24
assert len(table("PWROK.csv"))==16
assert len(table("Flottant.csv"))==16
assert [r[:2] for r in table("TrajetsRUN.csv")]==[["U601.5",n] for n in ("TP25.1","R40.1","U161.2","U110.6")]
assert len(table("SCCB.csv"))==24 and len(table("Charge.csv"))==9
prevloss={r[0]:float(r[2]) for r in table('../146-pwrok/Retours.csv')}
for n,_,u,v in table('Retours.csv'):
 if n=='CHGLED':assert 0<float(u)<=.352
 elif n=='PWROK':assert 0<float(u)<=4*.352
 elif n=='ARM_N':assert 0<float(u)<=3*.352
 else:assert float(u)<=prevloss.get(n,0)
assert [r[3:] for r in table('Plans.csv') if r[:2]==['GND','0']][0][0]=='1'
assert any(r[0]=='GND' and r[1]=='0.3' and r[-2:]==['69','69'] for r in table('Plans.csv'))
assert b["PWROK"]==(0,33.357,4)
assert Path('Jeux.csv').read_bytes()==Path('../146-pwrok/Jeux.csv').read_bytes()
assert all(float(r[-1])==0 for r in table('Voisinage.csv') if r[0]=='PWROK')
assert b["ARM_N"]==(0,31.119,5)
assert len(table('Horloge.csv'))==36
def covered(folder):
 return {(float(r[0]),float(r[1])) for r in table(folder+'ViasV33.csv') if r[2]=='0.3' and r[-1]=='1'}
# Le via de PRE2 s'est déplacé de 0,1 mm.
old=covered('../146-pwrok/')
assert {(x,78.3 if x==103.7 and y==78.4 else y) for x,y in old}<=covered('')
print('H147 · ARM_N relié à U601, 4 connexions ouvertes. Fabrication bloquée.')
