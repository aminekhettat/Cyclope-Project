import sys,csv,math,pcbnew as k
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
b=k.LoadBoard('../../Cyclope-P1E/Dossier/P1A.kicad_pcb')
def net(n,p):
 return next(a.GetNetname().split('/')[-1] for a in b.FindFootprintByReference(n).Pads() if a.GetNumber()==str(p))
assert net('U2',5)==net('C36',1)=='USB5'
assert net('U2',6)==net('U1',37)==net('C4',1)=='VBUS'
assert net('U2',9)==net('R3',1)=='ILIM'
assert net('U2',7)==net('C37',1)=='DVDT'
assert net('U2',1)==net('R4',2)==net('R16',1)=='UV'
for n in ('U2','R3','C36','C37','C4','R1','R2'):
 print(n,b.FindFootprintByReference(n).GetValue())
for nom,N,options in [('sourceH03',216,[0,1,2]),('accordH03',72,[3])]:
 a=lire(nom,N)
 with open(nom+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 for p in options:
  t=[x for x in a if int(x.get('port',3))==p]
  assert len(t)==72
  print('option',p,'I rampe max mA',round(max(x['irampe'] for x in t)*1000,3),'V sonde min',round(min(x['qualif'] for x in t),3),'I total régime établi mA',*[round(fn(x['iusb'] for x in t)*1000,3) for fn in (min,max)],'perte max mW',round(max(x['perte'] for x in t)*1000,2))
  for limite in (.0025,.1,.5,1.5):print('au-delà de',limite,'A',sum(x['iusb']>limite for x in t))
  for x in t:
   assert abs(x['milieu']-(.0005+(float(x['cc'])*606 if p else 0)))<.00001
   assert all(math.isfinite(float(v)) for key,v in x.items() if key!='banc')
