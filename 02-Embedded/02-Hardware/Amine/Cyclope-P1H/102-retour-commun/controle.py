"""Contrôle des exports archivés, sans les RAW."""
import csv,math
from pathlib import Path
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
a,b,c,d,e,g=map(read,['bilan','fin','fronts','ecarts','sensibilite','cadence'])
assert list(map(len,(a,b,c,d,e,g)))==[20,20,400,120,60,80]
for x,y in zip(a,b,strict=True):
 for k in ('cas','R_ohm','L_nH','profil','seuils_PCLK_atypiques','max_montees'):assert x[k]==y[k]
 for key,delta in [('capture_mV',.01),('Hmin',.00005),('Vmax',.00005),('avant_ns',.006),('apres_ns',.006)]:
  assert abs(float(x[key])-float(y[key]))<delta
 fs=[q for q in c if q['cas']==x['cas'] and q['profil']==x['profil']]
 assert len(fs)==20 and len(set((q['bit'],q['ligne']) for q in fs))==20
 assert float(x['capture_mV'])==min(float(q['marge_mV']) for q in fs)
assert max(float(x['ecart_max_mV']) for x in d)<2.6
assert len(set((x['cas'],x['VIO'],x['VOH']) for x in e))==60
for x in b:
 if x['profil']!='ESP':continue
 y,=[q for q in g if q['cas']==x['cas'] and q['MHz']=='24' and q['front_ns']=='1']
 assert abs(float(x['capture_mV'])-float(y['marge_mV']))<.12
 assert x['seuils_PCLK_atypiques']==y['seuils_atypiques']
for line in Path('synthese.txt').read_text().splitlines():
 f,t,n,m,k=line.split()
 rows=[q for q in g if q['MHz']==f and q['front_ns']==t]
 assert len(rows)==10 and int(n)==sum(float(q['marge_mV'])>=0 and int(q['seuils_atypiques'])==0 for q in rows)
 assert math.isclose(min(float(q['marge_mV']) for q in rows),float(m),abs_tol=.00051)
print('20 critères par pas, 400 contrôles temporels, 120 signaux, 60 amplitudes et 80 cas de cadence vérifiés')
