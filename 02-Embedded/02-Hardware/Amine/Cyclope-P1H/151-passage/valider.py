"""Comparer le DRC de la copie aux résultats H150. Aucun réseau ne doit régresser."""
from pathlib import Path
import csv,re
from collections import Counter
def table(file):
 return list(csv.reader(open(file),delimiter=';'))[1:]
def nets(p):
 return {a:(int(b),float(c),int(d)) for a,b,c,d in table(p)}
a=nets('../150-v33/Reseaux.csv');b=nets('Reseaux.csv')
assert set(a)==set(b)
assert all(b[n][0]<=a[n][0] for n in a)
assert [n for n in b if b[n][0]<a[n][0]]==[]
assert sum(t[0] for t in b.values())==3 and sum(t[2] for t in b.values())==315
assert Counter(re.findall(r'^\[(\w+)\]',Path('drc.rpt').read_text(),re.M))=={'unconnected_items':3}
assert 'ERC messages: 0  Errors 0  Warnings 0' in Path('erc.rpt').read_text()
assert 'Found 0 Footprint errors' in Path('drc.rpt').read_text()
assert len(table('Reperes.csv'))==166 and len(table('Achats.csv'))==50
assert sum(int(r[2]) for r in table('Achats.csv'))==135
assert min(float(r[-1]) for r in table('Jeux.csv'))>=.3
assert Path('Plan.html').read_text().count('class="stroked-text"')==166
with open('Evolution.csv','w') as stream:
 out=csv.writer(stream,delimiter=';',lineterminator='\n');out.writerow(['Signal','Ouverts H150','Ouverts H151','Pistes H150 mm','Pistes H151 mm','Vias H150','Vias H151'])
 for n in sorted(b):out.writerow([n,a[n][0],b[n][0],a[n][1],b[n][1],a[n][2],b[n][2]])
assert b["AL1"][0]==0 and len(table("AL1.csv"))==6
vias=table("Percages.csv")
assert len(vias)==315 and min(float(p[5]) for p in vias)>0
assert len(table('Mesure.csv'))==12
assert b["AL2"][0]==0 and len(table("AL2.csv"))==6 and len(table("MesureAL2.csv"))==12
assert len(table("Commandes.csv"))==12 and b["EN_CORE"][0]==0
assert {(float(t[0]),float(t[1])) for t in table("ViasV33.csv") if t[2]=="0.18" and t[-1]=="0"}=={(79.75,80.45),(84.,82.)}
assert len([t for t in table("ViasV33.csv") if t[2]=="0.18"])==28 and b["V33"][0]==0
assert {"V V33 150 380","V V33 179 395","T V33 1 179 377 153 377 180","T V33 1 153 377 150 380 180","T V33 1 179 377 179 395 180"}<=set(Path("pistes.txt").read_text().splitlines())
assert len(table("Voisinage.csv"))==140 and all(b[n][0]==0 for n in ("REQ_A","REQ_D","REQ_IO","ESP_EN"))
assert len(table("Couplage.csv"))==48 and b["EN_A"][0]==0
assert len(table("Reset.csv"))==24 and b["RESETB"]==(0,71.294,14)
assert len(table("Veille.csv"))==24 and b["PWDN"]==(0,67.102,7)
assert b["SIO_C"]==(0,29.331,3) and b["SIO_D"][0]==0
assert b["GPIO13"]==(0,29.593,2) and b["GATE_PWDN"][0]==0
assert b["GPIO12"]==(1,21.234,2) and len(table("Liaisons.csv"))==17
assert b["ARM38"]==(0,51.809,2)
assert all(float(r[-1])>=0.55 for r in table('Jeux.csv') if r[1]=='TP21') and b['CHGLED']==(1,3.599,1)
assert len(table('AccesTP.csv'))==30 and all(min(float(r[3]),float(r[5]))>0 for r in table('AccesTP.csv'))
assert not any(l.startswith("T ") and l.split()[2]=="3" for l in Path("pistes.txt").read_text().splitlines())
video=table("Video.csv");prev=table("../150-v33/Video.csv")
assert video==prev
assert len(video)==len(prev)==11 and all(b[n][0]==0 for r in video for n in (r[0],"A_"+r[0]))
assert b["RUN"]==(0,87.168,9) and b["GND"][2]==68
assert b["CLR2_N"][0]==0 and b["CLR2_N"][2]==6 and b["SCK"][0]==b["SDA"][0]==b["PG_MR"][0]==0
assert len(table("TransitoiresMR.csv"))==24
assert len(table("TransitoiresARM.csv"))==24
assert len(table("Branche.csv"))==24
assert len(table("PWROK.csv"))==16
assert len(table("Flottant.csv"))==16
assert [r[:2] for r in table("TrajetsRUN.csv")]==[["U601.5",n] for n in ("TP25.1","R40.1","U161.2","U110.6")]
assert len(table("SCCB.csv"))==24 and len(table("Charge.csv"))==9
prevloss={r[0]:float(r[2]) for r in table('../148-clk2/Retours.csv')}
for n,_,u,v in table('Retours.csv'):
 if n=='CHGLED':assert 0<float(u)<=.352
 elif n=='PWROK':assert 0<float(u)<=4*.352
 elif n=='ARM_N':assert 0<float(u)<=3*.352
 elif n in ("USB_DM","BOOT","Q2"):assert float(u)<=prevloss[n]+(.72 if n=="Q2" else .025)
 else:assert float(u)<=prevloss.get(n,0)
assert [r[3:] for r in table('Plans.csv') if r[:2]==['GND','0']][0][0]=='1'
assert any(r[0]=='GND' and r[1]=='0.3' and r[-2:]==['68','68'] for r in table('Plans.csv'))
assert b["PWROK"]==(0,33.357,4)
assert {r[0] for r in table("Jeux.csv")}=={r[0] for r in table("../148-clk2/Jeux.csv")}
assert all(float(r[-1])==0 for r in table('Voisinage.csv') if r[0]=='PWROK')
assert b["ARM_N"]==(0,31.425,5)
assert len(table('Horloge.csv'))==36
def covered(folder):
 return {(float(r[0]),float(r[1])) for r in table(folder+'ViasV33.csv') if r[2]=='0.3' and r[-1]=='1'}
assert b["BOOT"]==(0,11.565,1) and b["CLK2"]==(0,1.645,0) and b["ARM_RC"]==(0,2.166,0)
assert len(table("Temporisation.csv"))==18
print('H151 · 3 ouvertures. Comparaison de la distribution V33 avec H148.')
before,after=covered('../148-clk2/'),covered('')
print('V33 à 0,30 mm',len(before),'puis',len(after),'sur 28')
# Les deux vias V33 déplacés en H149 conservent leurs connexions à U601.
translation={(102.6,80.75):(102.55,80.8),(103.7,78.3):(103.6525,78.5325)}
def sites(folder):return {(float(r[0]),float(r[1])) for r in table(folder+"ViasV33.csv") if r[2]=="0.3"}
assert {translation.get(p,p) for p in sites("../148-clk2/")}==sites("../149-rc/")==sites("../150-v33/")
assert set(translation)<=before and len(before)==22
translation[(102.6,80.75)]=(102.5175,80.84)
before={translation.get(p,p) for p in before}
assert {translation.get(p,p) for p in sites("../148-clk2/")}==sites("")
assert len(after)>=22 and before<=after, "Échec de couverture V33 à 0,30 mm. Fabrication bloquée."
assert len(table('Distribution.csv'))==28
assert b["SCK"]==(0,29.313,2) and min(float(r[5]) for r in vias if r[3]=='R13.1')>=.10
mesh={(n,int(d)):float(r) for n,d,_,r,_,_ in table('Resistance.csv')}
assert len(mesh)==12
for n in ('H148','H149','H150','H151'):
 assert abs(mesh[n,10]/mesh[n,5]-1)<.02
assert all(mesh['H150',step]<mesh['H149',step] for step in (20,10,5))
assert all(mesh['H151',step]<mesh['H149',step] for step in (20,10,5))
