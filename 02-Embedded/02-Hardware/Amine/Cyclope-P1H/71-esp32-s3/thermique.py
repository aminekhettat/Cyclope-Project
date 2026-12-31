"""Étude de sensibilité par substitution du seul lien mécanique dans H20."""
import csv,math,re,itertools,sys
from pathlib import Path
src=Path('../20-module/contactH20.cir').read_text()
cases=[]
for h,solder,shift in itertools.product([.86,.96,1.06],[0,.05,.1],[-.1,0,.1]):
 gap=4.3-h-solder+shift
 cases.append([h,solder,shift,round(gap,3),round(gap-1.1,3),round(gap-1.9,3),round(100*(1-(gap-1.9)/1.8),2)])
def save(name,columns,rows):
 with open(name+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(columns.split());w.writerows(rows)
save('contact','Hauteur_mm Brasure_mm Erreur_Y_mm Jeu_mm Air_pad_initial_mm Après_bossage_mm Compression_pct',cases)
def path(t,air=0,boss=0):
 return 2+1000*(t/3+air/.026+boss/150)/49
r=[('Plaque_H20',3.687763713),('Pad_initial',path(1.1,2.19)),('Comblement',path(3.29)),('Bossage',path(1.39,0,1.9)),('Bossage_jeu_max',path(max(x[5] for x in cases),0,1.9))]
save('liaison','Cas R_K_W',r)
deck=re.sub(r'^\.step param rij list .*$', '.step param rij list '+' '.join(str(round(v,9)) for _,v in r),src,flags=re.M)
Path('contactH71.cir').write_text(deck)
if len(sys.argv)==1:sys.exit()
log=Path('contactH71.log').read_text()
assert 'Total elapsed time' in log and not re.search(r'warning:|error:|failed',log,re.I)
steps=[dict((k,float(v)) for k,v in re.findall(r'(\w+)=(\S+)',s)) for s in log.splitlines() if s.startswith('.step')]
assert len(steps)==60
vals=[[float(l.split()[1]) for l in block.splitlines() if l.strip() and l.split()[0].isdigit()] for block in log.split('Measurement: ')[1:]]
assert len(vals)==8 and all(len(v)==60 for v in vals)
data=[]
for i,st in enumerate(steps):
 j=int(st['idx'])
 label,value=min(r,key=lambda x:abs(x[1]-st['rij']))
 assert abs(value-st['rij'])<.01
 data.append(['RAB'[j//4],['charge','porté'][j%2],['non','oui'][j%4//2],label,*[round(v[i],4) for v in vals]])
save('temperatures','Arch Usage Plaque Liaison PCB Source_ESP Jonction_PMIC Façade Local Peau Cellule Alu',data)
prev=list(csv.reader(open('../20-module/temperatures.csv'),delimiter=';'))
for x in data:
 if x[3]=='Plaque_H20':
  y,=[a for a in prev if a[:3]==x[:3] and a[3]=='cale_ajustée']
  assert max(abs(p-float(q)) for p,q in zip(x[4:],y[5:]))<.01
 if x[0]=='A' and x[2]=='oui' and x[1]=='porté':print(x)
