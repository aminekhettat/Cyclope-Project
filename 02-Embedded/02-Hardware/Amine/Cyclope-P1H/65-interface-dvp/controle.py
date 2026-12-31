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
 base=name+'H65'
 log=Path(base+'.log').read_text().lower()
 assert 'total elapsed time' in log and not any(s in log for s in ('warning:', 'failed','error:', 'not found'))
 return lire(base,n)
import numpy as np
from itertools import product
def parse(src):
 raw=Path(src).read_bytes()
 h,b=raw.split('Binary:\n'.encode('utf-16le'),1)
 cols=[x.split()[1][2:-1].upper() for x in h.decode('utf-16le').splitlines() if x.startswith('\t')][1:]
 assert set(cols)=={'PCLK','HREF','VSYNC',*['D'+str(i) for i in range(8)]}
 tab=np.frombuffer(b,dtype=[('t','<f8'),('v','<f4',(11,))])
 pieces=np.split(tab,np.nonzero(np.diff(abs(tab['t']))<0)[0]+1)
 assert len(pieces)==27
 out=[]
 for p,r in zip(pieces,read('lignes',27)):
  t=abs(p['t'])*1e9-1
  assert t[-1]>28.99
  for k,x in zip(cols,p['v'].astype(float).T):
   assert abs(x[0])<.001 and abs(x[-1]-1)<.01,(k,r,x[-1])
   for level in (1.,.95,.90):
    # Niveaux minimaux du modèle H64 sans défaut, puis point nominal
    for vio in (2.67266,2.8):
     mode=int(r['mode'])
     v=3.094 if mode==2 else vio
     f=level if mode!=2 else 1.
     hi,lo=(1.92,.56) if mode==1 else (.75*3.465,.25*3.094)
     if mode==2 and (level<1 or vio<2.8):continue
     up=v*(1-f+x*(2*f-1))
     down=v-up
     def edge(y,threshold):
      valid=y>=threshold
      crossings=np.flatnonzero(valid[1:]!=valid[:-1])+1
      return (float(t[crossings[-1]]) if len(crossings) and valid[-1] else None,len(crossings))
     rise,n=edge(up,hi)
     fall,m=edge(-down,-lo)
     half,_=edge(x,.5)
     out.append(dict(**r,net=k,amplitude=f,Vsource=v,MH_mV=round(1000*(v*f-hi),3),ML_mV=round(1000*(lo-v*(1-f)),3),
      pic_V=round(float(up.max()),5),creux_V=round(float(down.min()),5),montee_ns=rise,descente_ns=fall,t50_ns=half,
      fronts_montants=n,fronts_descendants=m,statut='unique' if n==m==1 and rise!=None and fall!=None else 'invalide'))
 return out
def window(rows):
 summaries=[]
 for c,m,r,v,f in product(('0','1','2'),('0','1'),('0.1','22','47'),(2.67266,2.8),(1.,.95,.90)):
  a=[x for x in rows if (x['corner'],x['mode'],x['rs'],x['Vsource'],x['amplitude'])==(c,m,r,v,f)]
  assert len(a)==11
  # Phase théorique 180 degrés. Coût inter-boîtiers à titre de stress uniquement.
  for freq in (12,24,48,54):
   span=500/freq
   penalty=11.5 if m=='1' else 0
   invalid=sum(x['statut']!='unique' for x in a)
   last=max([max(x['montee_ns'],x['descente_ns']) for x in a if x['statut']=='unique'] or [0])
   summaries.append(dict(corner=c,mode=m,rs=r,Vsource=v,amplitude=f,MHz=freq,invalides=invalid,
    min_MH_mV=min(x['MH_mV'] for x in a),min_ML_mV=min(x['ML_mV'] for x in a),
    perte_interboitiers_ns=penalty,reste_ns=round(span-last-penalty-.03,4) if not invalid else ''))
 return summaries
def pw():
 rows=read('sortie',18)
 for r in rows:
  v=[3.3,3,3.6][int(r['coin'])]
  r['surplus_V']=round(r['hi']-v,4)
  r['stabilisation_ns']=round(max(r['haut'],r['bas'])*1e9-1,4)
 save('sortie',rows)
if __name__=='__main__':
 if len(sys.argv)>1:
  rows=parse(sys.argv[1])
  save('fronts',rows)
  save('fenetres',window(rows))
 pw()
def arrays():
 rows=read('reseau',24)
 for r in rows:
  v=[3.3,3,3.6][int(r['coin'])]
  r['surplus_V']=round(r['hi']-v,4)
  r['stabilisation_ns']=round(max(r['haut'],r['bas'])*1e9-1,4)
 save('reseau',rows)
 print('Réseaux',max(x['surplus_V'] for x in rows),min(x['lo'] for x in rows),max(x['stabilisation_ns'] for x in rows))
if __name__=='__main__':arrays()
