"""Contrôle d'intervalles sur résistances de branche en mΩ à chaud."""
from modele import *
import sys
pins=(10,14,15,21,23)
floors=(2705,1430,2605)
def lire(path):
 records=read(path)
 if len(records)!=5 or {r['J2'] for r in records}!=set(map(str,pins)):
  raise ValueError('Attendu une ligne par broche 10, 14, 15, 21 et 23')
 data={}
 for r in records:
  x,u=map(float,(r['R_mOhm'],r['Erreur_max_mOhm']))
  if not (math.isfinite(x+u) and x>=0 and u>=0):raise ValueError('Mesure ou erreur invalide')
  data[int(r['J2'])]=(max(0,x-u),x+u)
 return [data[p] for p in pins]
def control(bounds):
 for label in cases:
  # Les trois allers sont monotones. Explorer les extrémités des deux retours
  # et les limites court-circuit / circuit ouvert du lien entre masses.
  results=[]
  for a,b,t in product(bounds[0],bounds[4],(0.,math.inf)):
   v=(a,bounds[1][1],bounds[2][1],bounds[3][1],b,t)
   results.append((calc(label,*v),v))
  out=[]
  for i in range(3):
   y,v=min(results,key=lambda x:x[0][i])
   out.extend([y[i],y[i]-floors[i],v[0],v[4],v[5]])
  yield [*label,*out,int(min(out[1::5])>=0)]
def report(bounds,outfile):
 data=list(control(bounds))
 fields=' '.join(s+'_'+p for s in ('IO','DV','AV') for p in ('min_mV','marge_mV','R10_mOhm','R23_mOhm','Lien_mOhm'))
 write(outfile,' '.join(names)+' '+fields+' Garde_CC_seule',data)
 print(outfile,sum(t[-1] for t in data),'sur',len(data),'marges minimales mV',*[round(min(t[i] for t in data),5) for i in (7,12,17)])
if __name__=='__main__':
 if len(sys.argv)!=3:raise SystemExit('reception.py Mesures.csv Sortie.csv')
 out=Path(sys.argv[2])
 if out.exists():raise FileExistsError(out)
 report(lire(sys.argv[1]),out)
