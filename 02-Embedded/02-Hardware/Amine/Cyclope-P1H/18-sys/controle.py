"""Croisement SYS et enveloppe de charge, Python 3."""
import sys,csv,math
from pathlib import Path
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def save(n,rows):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def read(n,k):
 text=Path(n+'.log').read_text()
 assert 'Total elapsed time' in text and 'tolerance relaxed' not in text and '\tfailed' not in text
 return lire(n,k)
a=read('radioH18',108)
p=read('perteH18',180)
t=read('toucheH18',72)
b=read('budgetH18',280)
for r in a:
 assert max(r['dt315'],r['dt300'])<201e-6
 r['marge_T']=r['detect']-3.15
 r['rejet20']=int(r['dt315']>=20e-6)
for r in p:
 r['marge27_us']=(r['enloss']-r['low'])*1e6-20
 r['marge20_us']=(r['logic']-r['low'])*1e6-20
for r in t:
 r['risque']=int(r['pressed']<=3.15)
for r in b:
 v,i,z,e=[float(r[k]) for k in ('openv','amp','path','eff')]
 r['theorie']=(v+math.sqrt(v*v-4*z*3.3*i/e))/2
 r['erreur_mV']=1000*(r['low']-r['theorie'])
 r['marge_T']=r['low']-3.15
 r['marge_S']=r['low']-3.
 r['marge_R']=r['low']-2.7
 r['cible']=int(r['low']>=3.2)
assert max(abs(r['erreur_mV']) for r in b)<3
for n,rows in [('radioH18',a),('perteH18',p),('toucheH18',t),('budgetH18',b)]:save(n,rows)
for j in ('0','1','2','3','4','5'):
 r=next(r for r in a if r['scene']==j and r['series']=='0.1' and float(r['cap'])==100e-9)
 print('H07',j,'min',round(r['detect'],4),'durées sous 3,15 et 3 V, µs',*[round(r[k]*1e6,2) for k in ('dt315','dt300')])
for z in sorted(set(r['series'] for r in a),key=float):
 aa=[r for r in a if r['series']==z and int(r['scene'])<4]
 pp=[r for r in p if r['series']==z]
 tt=[r for r in t if r['series']==z]
 print('R',z,'min radio',round(min(r['detect'] for r in aa),4),'min touche',round(min(r['pressed'] for r in tt),4),'avance positive 2,7 V sur 30',sum(r['marge27_us']>0 for r in pp))
print('Erreur max mV',max(abs(r['erreur_mV']) for r in b))
out=[]
for v in (3.32,3.6,3.9,4.2):
 for z in (.1,.15,.19,.25,.32,.485,.52):
  for target in (3.15,3.2):
   e=.84
   out.append(dict(Vsource=v,Rohm=z,Vmin=target,Amax=round((v-target)*target*e/(3.3*z),4),Vsource_858mA=round(target+z*3.3*.858/(target*e),4)))
save('limites',out)
for r in b:
 if float(r['openv'])==3.32 and float(r['eff'])==.84 and float(r['amp'])==.858:print(r['path'],round(r['low'],4))
q=read('seuilH18',144)
for r in q:
 r['qualif20']=int(r['below']>=20e-6)
 r['marge_en']=r['enmin']-1.03
 r['marge_depart']=r['init']-1.13
save('seuilH18',q)
for v in sorted(set(r['threshold'] for r in q)):
 f=[r for r in q if r['threshold']==v and float(r['drive'])==.8]
 print(v,'µs',*[round(r['below']*1e6,2) for r in f])
print('EN min par commande',*[min(r['enmin'] for r in q if float(r['drive'])==v) for v in (.8,1,2)])
