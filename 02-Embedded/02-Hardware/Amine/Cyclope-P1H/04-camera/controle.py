"""Lecture seule de P1E, comparaison au plan et aux bancs H04."""
import csv,sys,math,pcbnew as k
from pathlib import Path
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def read(name):
 with open(name,encoding='utf-8-sig') as f:return list(csv.reader(f,delimiter=';'))[1:]
def write(name,rows):
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
E=Path('../../Cyclope-P1E/Dossier')
b=k.LoadBoard(str(E/'P1A.kicad_pcb'))
def fp(n):return b.FindFootprintByReference(n)
def pad(n,i):return next(p for p in fp(n).Pads() if p.GetNumber()==str(i))
def net(n,i):return pad(n,i).GetNetname().split('/')[-1]
def xz(p):return round(p.x/1e6-70,4),round(70-p.y/1e6,4)
data=read(E/'CAM1.csv')
mapping={int(j):(s,r,int(p),g) for s,r,p,g,j,_ in read('../../Cyclope-P1G/12-interface/affectation.csv')}
rows=[]
for num,s in data:
 j=int(num);r=net('J2',j);dst='';gpio=''
 if s=='NC':assert r.startswith('unconnected-')
 elif j in (2,15):assert r=='GND'
 elif j in (4,10,11):
  t={4:19,10:16,11:18}[j];dst=f'U1.{t}';assert r==net('U1',t)
 else:
  label,r2,p,gpio=mapping[j]
  assert s.replace('-','')=={**{'Y'+str(i+2):'D'+str(i) for i in range(8)},'XCLK':'MCLK'}.get(label,label)
  dst=f'U4.{p}'
  assert r2==net('U4',p)
  if j in (6,13):
   z={6:'R33',13:'R32'}[j]
   assert net(z,2)==r and net(z,1)==r2 and fp(z).GetValue()=='0R'
   dst=z+' → '+dst
  else:assert r==r2
 x,h=xz(pad('J2',j).GetPosition())
 assert h==.5*(j-1)-8.25
 rows.append(dict(contact=j,plan=s,reseau_P1E=r,destination=dst,GPIO=gpio,x=x,z=h))
assert len(rows)==len(set(t['contact'] for t in rows))==24 and len(mapping)==16
write('contacts',rows)
pts=[xz(p) for i in fp('J2').GraphicalItems() if isinstance(i,k.PCB_SHAPE) and i.GetLayer()==k.B_Fab for p in (i.GetStart(),i.GetEnd())]
print('J2 B.Fab P1E X,Z',[(min(t),max(t)) for t in zip(*pts)])
scene={r[0]:list(map(float,r[1:7])) for r in read('../01-faisabilite/Integration.csv')}
for n in ('J2','CAM1 contacts','Carte'):print(n,scene[n])
x0,x1,y0,y1,z0,z1=scene['CAM1 contacts']
delta=(z0+z1-rows[0]['z']-rows[-1]['z'])/2
print('Décalage axial Z mm',delta,'soit',2*delta,'pas')
print('Longueur libre théorique mm',math.pi+12.55841-7.2+4.5)
a=lire('railsH04',42)
for t in a:
 assert all(math.isfinite(t[i]) for i in ('a_min','io_min','d_min','a200','p_max'))
 assert abs(t['a_min']-(min(2.8*float(t['tol']),float(t['sys'])-.25)-.007))<1e-5
 t['hors_plage_capteur']=int(t['a_min']<2.6 or t['d_min']<1.425 or t['io_min']<1.71)
write('railsH04',a)
print('Cas hors plage',sum(t['hors_plage_capteur'] for t in a))
for s in sorted(set(t['sys'] for t in a)):
 v=[t for t in a if t['sys']==s]
 print('SYS',s,'Amin',min(t['a_min'] for t in v),'A200',min(t['a200'] for t in v),'Pmax mW',round(max(t['p_max'] for t in v)*1000,3))
a=lire('delaisH04',162)
for t in a:
 t['ordre']=int(t['t_io']<t['t_a']<t['t_d'])
 t['attente_ms']=round(1000*(t['t_p']-t['t_d']),5)
 t['conforme_modele']=int(t['ordre'] and t['attente_ms']>=5)
write('delaisH04',a)
for g,h in sorted(set((t['gap'],t['holdoff']) for t in a)):
 v=[t for t in a if (t['gap'],t['holdoff'])==(g,h)]
 assert len(v)==27
 print(g,h,'ordre',sum(t['ordre'] for t in v),'attente min ms',min(t['attente_ms'] for t in v),'acceptés',sum(t['conforme_modele'] for t in v))
mp=[p.GetBoundingBox() for p in fp('J2').Pads() if p.GetNumber()=='MP']
assert len(mp)==2
tip=max(70-m.GetTop()/1e6 for m in mp)
edge=scene['Carte'][5]
assert abs(tip-6.05)<1e-5
print('Z MP max actuel, recentré, dépassement mm',*[round(t,3) for t in (tip,tip+delta,tip+delta-edge)])
print('Translation Z minimale du PCB pour 0,30 mm de réserve',round(tip+delta+.3-edge,3))
a=lire('fuiteH04',120)
for t in a:
 r,c,v,i=map(float,(t['path'],t['cap'],t['vio'],t['leak']))
 for tm in (10,50,100):
  assert abs(t['v'+str(tm)]-(i*r+(v-i*r)*math.exp(-tm/1000/r/c)))<.0002
write('fuiteH04',a)
for r in sorted(set(t['path'] for t in a),key=float):
 v=[t for t in a if t['path']==r]
 print('Décharge',r,'sous 100 mV sur 24 à 10, 50, 100 ms',*[sum(t['v'+str(tm)]<.1 for t in v) for tm in (10,50,100)])
