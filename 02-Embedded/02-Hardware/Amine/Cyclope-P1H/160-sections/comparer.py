"""Conserver les charges H156 pour comparer le seul trajet AL1."""
from modele import *
import os,shutil,tempfile
base=Path('../156-distribution').resolve()
here=Path.cwd()
sys.path.insert(0,str(base))
os.chdir(base)
try:import thermique as t
finally:os.chdir(here)
out=[]
for rev,folder in [(155,'../155-serigraphie/KiCad'),(159,'../159-passage/Passage'),(160,'Renfort')]:
 with tempfile.TemporaryDirectory() as d:
  folder2=Path(d)/'pcb'
  shutil.copytree(folder,folder2)
  area,layer,width,cu,length=t.sections(str(folder2/'Cyclope.kicad_pcb'))['AL1']
 row,=c.read(f'{rev}-AL1.csv' if rev!=160 else 'AL1-0.02.csv')
 r20=float(row['R_mOhm'])
 assert float(row['Pas_mm'])==.02 and float(row['Residu_A'])<1e-7
 for load in c.read(base/'Pertes.csv'):
  if load['Revision']!='156' or load['Reseau']!='AL1':continue
  coin=load['Coin']
  temp={'Nominal':20,'Froid':0,'Bas':70,'Resistif':70}[coin]
  factor=.8 if coin=='Resistif' else 1
  r=r20*(1+.00393*(temp-20))/factor
  eff=float(load['Eff_A']);pic=float(load['Pic_A'])
  section=area*factor/.0254**2
  lim,dt=t.check(section,eff)
  out.append([rev,load['Profil'],coin,layer,width,cu,section,lim,dt,eff,pic,r,r*pic,r*eff**2])
assert len(out)==72
c.emit('Pertes','Rev Profil Coin Couche Largeur_mm Cu_um Section_mil2 I10_A Classe_C Eff_A Pic_A R_mOhm Chute_mV P_mW',out)
for r in out:
 if r[1]=='Capture_TX' and r[2]=='Bas':print(r)
for name,keys in [('Domaine',6),('Marges',5)]:
 old=c.read(ref/(name+'.csv'));new=c.read(name+'.csv')
 assert len(old)==len(new)
 for a,b in zip(old,new):
  offset=int(name=='Marges')
  assert list(a.values())[offset:offset+keys]==list(b.values())[offset:offset+keys]
  for k in (['Passe40','Passe80'] if not offset else ['Filtre']):
   assert int(b[k])>=int(a[k])
