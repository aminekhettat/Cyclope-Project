from pathlib import Path
import csv,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0],delimiter=';',lineterminator='\n')
  w.writeheader()
  w.writerows(rows)
def read(name,n):
 base=name+'H64'
 log=Path(base+'.log').read_text().lower()
 assert 'total elapsed time' in log and not any(s in log for s in ('warning:', 'failed','error:', 'not found'))
 return lire(base,n)
from itertools import product
def table(p):
 with open(p+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
def key(x):return tuple(float(x[k]) for k in ('r','mode','profile','profil_paras','high'))
data=read('masse',192)
ref={key(x):x for x in table('mailles')}
assert set(map(key,data))==set(ref)==set(product([.04,.075,.147106,.25],range(4),range(3),range(2),range(2)))
assert len(table('sensibilite'))==128 and len(table('cuivre'))==18
assert [(r['contact'],r['plan']) for r in table('../04-camera/contacts') if r['contact'] in ('2','4','10','11','15')]==[('2','AGND'),('4','AVDD_2V8'),('10','DVDD_1V5'),('11','DOVDD_2V8'),('15','DGND')]
assert {r[0]:r[1] for r in csv.reader(open('../53-integration/plan-sondes.csv'),delimiter=';') if r[0] in ('TP14','TP15','TP16','TP17')}=={'TP14':'VIO','TP15':'V28','TP16':'V15','TP17':'GND'}
for x in data:
 z=ref[key(x)]
 x['erreur_max_mV']=round(1000*max(abs(x[k]-float(z[k])) for k in 'imin imax iss amin amax assv dmin dmax dss gd ga peakg diff'.split()),6)
 x['marge_mV']=round(1000*min(x['imin']-2.7,x['amin']-2.6,x['dmin']-1.425,3-x['imax'],3-x['amax'],1.575-x['dmax']),6)
 x['statut']='hors plage' if x['marge_mV']<0 else 'dans la fenêtre simulée'
assert max(r['erreur_max_mV'] for r in data)<.1
save('mesures',data)
summ=[]
for mode in range(4):
 for paras in range(2):
  rows=[r for r in data if int(r['mode'])==mode and int(r['profil_paras'])==paras]
  summ.append(dict(mode=mode,paras=paras,cas=len(rows),hors_plage=sum(r['marge_mV']<0 for r in rows),IO_min=min(r['imin'] for r in rows),A_min=min(r['amin'] for r in rows),D_min=min(r['dmin'] for r in rows),ecart_mV=max(r['erreur_max_mV'] for r in rows)))
save('bilan',summ)
print('Cas',len(data),'hors plage',sum(r['hors_plage'] for r in summ),'écart maximal mV',max(r['ecart_mV'] for r in summ))
for fault,want in [(False,31),(True,47)]:
 a=[x for x in data if (int(x['mode'])>=2)==fault]
 assert len(a)==96 and sum(x['marge_mV']<0 for x in a)==want
 if not fault:
  assert sum(x['imin']<2.7 for x in a)==31
  assert sum(x['imin']<2.7 and x['dmin']<1.425 for x in a)==12
assert all(x['amin']>2.6 for x in data)
for arch,n in [('H60',10),('H63',10),('IO_precis',28),('ALDO_290',28)]:
 a=[x for x in table('sensibilite') if x['variante']==arch]
 assert len(a)==32 and sum(float(x['marge_mV'])>=0 for x in a)==n
