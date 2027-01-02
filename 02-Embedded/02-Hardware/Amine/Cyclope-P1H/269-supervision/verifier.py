"""Rejeu des phases de H232 avec mesures différentielles locales sur trois composants."""
from pathlib import Path
import csv,os,sys
home=Path.cwd()
base=(home/'../232-courant').resolve()
sys.path.insert(0,str(base))
os.chdir(base)
import charges as h
def load(path):
 with path.open() as f:return {r['Port']:r for r in csv.DictReader(f,delimiter=';')}
def matrix(folder,fab,net,step):
 path=f'{fab}-{net}-{step}-Z.csv'
 a=load(folder/path);b=load(base/path)
 assert set(a)==set(b)|{'U81','U56','U301'}
 assert max(float(r['Residuel_A']) for r in a.values())<1e-7
 err=max(abs(float(a[i][j])-float(b[i][j])) for i in b for j in b)
 errors.append([fab,net,step,err])
 return a
rows=[];errors=[];sums=[]
for fab in 'JP':
 for mesh,step in [('Fin',('0.11','0.14')),('Large',('0.16','0.20'))]:
  z={n:matrix(home,fab,n,s) for n,s in zip(('V33','GND'),step)}
  for key,seq in h.scenarios(fab):
   for j,(d,c,v,m,fail) in enumerate(seq):
    k=1+.00393*(key[2]-20)
    def loss(n,u):return k*sum(float(z[n][u][p])*i for p,i in c[n].items())
    def total(u):return loss('V33',u)+loss('GND',u)
    if mesh=='Fin':assert abs(total('radio')-(94-m['WROOM']*1000))<.2
    low=max(3150+total('U81'),3000+total('radio'))
    for u in ['U81','U56','U301','radio']:
     drop=total(u)
     rows.append([*key,j,d,mesh,u,loss('V33',u),loss('GND',u),drop,3094-drop,3300-drop,low,fail or 'OK'])
  sel=[r for r in rows if r[0]==fab and r[9]==mesh and r[10]=='U81']
  for profile in h.profiles:
   sample=[r for r in sel if r[5]==profile]
   r=max(sample,key=lambda x:x[16])
   sums.append([fab,mesh,profile,len(sample),min(x[13] for x in sample),max(x[13] for x in sample),r[16],3300-r[16],r[1],r[7],r[17]])
os.chdir(home)
h.write('Supervision','Fab Coin Cu_C Voc_V Cellule_ohm Profil USB_A Phase ms Maille Port Aller_mV Retour_mV Chute_mV Si3094_mV Si3300_mV Minimum_U3_mV Echec_H232',rows)
h.write('Mesure','Fab Maille Profil Cas Chute_min_mV Chute_max_mV Minimum_U3_mV Marge3300_mV Coin Phase Echec_H232',sums)
h.write('Influence','Fab Net Pas_mm Ecart_max_H232_mOhm',errors)
assert len(sums)==24
print(len(rows),max(r[16] for r in rows),max(e[-1] for e in errors))
