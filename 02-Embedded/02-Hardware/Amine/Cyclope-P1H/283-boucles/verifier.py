"""Comparer les courants de branche et les enveloppes des deux maillages."""
from pathlib import Path
import csv,re,hashlib
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(r)
def log(name):
 s=Path(name+'.txt').read_text()
 assert 'Total elapsed time:' in s and hashlib.sha256(Path(name+'.cir').read_bytes()).hexdigest()==s.splitlines()[0]
 m={(j,k):float(v) for j,k,v in re.findall(r'^m(\d+)_(\w+): .*?=([-+0-9.eE]+)',s,re.M)}
 assert len(m)==36
 return m
ref=read('Attendus');other=read('AttendusOrigine')
one=log('Boucle');two=log('Origine')
out=[]
for a,b in zip(ref,other):
 k=a['Index'],a['Nom']
 assert k==(b['Index'],b['Nom'])
 v=float(a['Courant_A']);q=float(b['Origine_A'])
 assert abs(v-q-float(b['Delta_A']))<1e-10
 out.append([a['Temps_us'],a['Nom'],v,one[k],two[k]+q,1000*(one[k]-v),1000*(two[k]+q-v)])
save('Accord','Temps_us Nom Calcul_A Initial_A Translate_A ErreurInit_mA ErreurTranslate_mA',out)
for j in [-2,-1]:print(j,max(abs(r[j]) for r in out))
table=[]
for f in 'JP':
 for mesh in ['fin','large']:
  rows=read('Resultats-'+f+'-'+mesh)
  assert len(rows)==96 and max(float(r['Residuel_A']) for r in rows)<1e-7
  for r in rows:
   if r['De_us']!='600' or r['A_us']!='610' or r['Mode']!='complet':continue
   peak,rms=[float(r[k]) for k in ('Pic_A','RMS_A')]
   sec=.6273096981091864*.6*.015
   power=1.1965*2.48563385345722*rms**2
   dt=(rms/(sec*1e-6))**2*1.724e-8*1.1965*1.e-5/(8960*385)
   table.append([f,mesh,r['Aux'],r['Pas_ns'],peak,rms,power,dt*1.e3,r['Liaison_A'],r['U3min_V'],r['U3max_V'],r['U4min_V'],r['U4max_V']])
save('Synthese','Cuivre Maille Aux Pas_ns Pic_A RMS_A P_mW DeltaT_mK Liaison_A U3min_V U3max_V U4min_V U4max_V',table)
assert len(table)==32
third=log('Variation')
ok=[]
for a,b in zip(ref,read('AttendusVariation')):
 k=a['Index'],a['Nom']
 assert k==(b['Index'],b['Nom'])
 v=float(a['Courant_A']);q=float(b['Variation_A'])
 assert abs(v-q-float(b['Delta_A']))<1e-10
 ok.append([a['Temps_us'],a['Nom'],v,third[k]+q,1000*(third[k]+q-v)])
save('Variation','Temps_us Nom Calcul_A LTspice_A Delta_mA',ok)
print('Maximum mA',max(abs(r[-1]) for r in ok))
assert len(ok)==36 and max(abs(r[-1]) for r in ok)<1
