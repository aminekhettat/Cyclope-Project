from pathlib import Path
import csv,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def table(p):
 with open(p+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
def export(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
s=Path('nappeH73.log').read_text().lower()
assert 'total elapsed time' in s and not any(k in s for k in ('warning:', 'failed','error:'))
rows=lire('nappeH73',128)
for r in rows:
 r['IO_hors']=int(r['imin']<2.7 or r['imax']>3)
 r['A_hors']=int(r['amin']<2.6 or r['amax']>3)
 r['D_hors']=int(r['dmin']<1.425 or r['dmax']>1.575)
 r['IO_manqué']=int(r['imin']<2.7 and r['mi']>=2.7)
 r['D_manqué']=int(r['dmin']<1.425 and r['md']>=1.425)
export('mesures',rows)
stats=[]
for opt in '01':
 for modes in ['01','23']:
  q=[v for v in rows if v['mode'] in modes and v['option']==opt]
  assert len(q)==32
  stats.append(dict(option=opt,modes=modes,n=len(q),**{k:sum(v[k] for v in q) for k in list(rows[0])[-5:]},IO_min=min(v['imin'] for v in q),IO_max=max(v['imax'] for v in q),perte_max=max(v['perte'] for v in q)))
export('bilan',stats)
thresholds=[]
for x in table(str(next(Path('..').glob('61-*'))/'seuils')):
 if float(x['erreur_R']):continue
 low,limit=map(float,(x['charge_min'],x['limite_service']))
 for mult in [1,2,3,4]:
  for k in range(1,25):
   v=k*mult/20
   thresholds.append(dict(rail=x['rail'],diviseur=mult,consigne=k/20,seuil=v,marge_chute=round(v-limit,6),marge_demarrage=round(low-v,6),strict=int(limit<v<low)))
export('seuils',thresholds)
assert len(thresholds)==288 and not any(x['strict'] for x in thresholds if x['rail']!='AVDD')
reps=table('../68-isolement-usb/reperes')
a=[r for r in reps if r['Type']=='Composant']
removed='U321 U601 C321 C601'.split()
assert len(a)==120
for name,rows in [('H68',a),('Intégré',[dict(r,Code='C5754303') if r['Repère imprimé']=='U301' else r for r in a if r['Repère imprimé'] not in removed])]:
 print(name,len(rows),len(set(r['Code'] for r in rows)))
old=sum(float(r['Réserve_mm2']) for p in ['empreintes','correspondance'] for r in table('../69-surface/'+p) if list(r.values())[0] in removed+['U301'])
print('Gain',old-12-2.85071)
