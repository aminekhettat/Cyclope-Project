"""Contrôle du seuil vidéo par phase sur les traces d'origine et les coins inversés."""
import csv,math,hashlib,struct,sys,re
from pathlib import Path
sys.path.insert(0,'../100-pont')
from pont import sources,read
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def extract(raw,case):
 stem='coin'+str(case)+'H101'
 assert raw.with_suffix('.cir').read_bytes()==Path(stem+'.cir').read_bytes()
 assert hashlib.sha256(raw.with_name('TPS63802_TRANS.LIB').read_bytes()).hexdigest()=='451d9f1371068a6100666a1a80d32989ecd7073823b96e9a96cc998e4f9eb7df'
 log=Path(stem+'.log').read_text()
 assert 'Total elapsed time:' in log and 'failed' not in log.lower()
 h,b=raw.read_bytes().split('Binary:\n'.encode('utf-16le'))
 names=[x.split()[1] for x in h.decode('utf-16le').splitlines() if x.startswith('\t')]
 assert names==['time','V(en)','V(esp)','V(load)','V(out)','V(pg)','V(vin)','I(L1)','I(Vsys)','L1:flux']
 groups=[[] for i in range(760)]
 last=-1
 for t,*v in struct.iter_unpack('<d9f',b):
  t=abs(t)*1e6
  assert t>=last and all(math.isfinite(x) for x in v)
  groups[min(int(t),759)].append(v);last=t
 assert abs(last-760)<.001 and all(groups)
 assert max(x[2] for g in groups for x in g)<.85801 and min(x[2] for g in groups[576:674] for x in g)>.85799
 rows=[]
 for i,g in enumerate(groups):
  row=dict(test=case,debut_us=i)
  for n,s in zip(names[1:9],zip(*g)):
   row[n+'_min']=round(min(s),6);row[n+'_max']=round(max(s),6)
  rows.append(row)
 for name,fn,tag,start,end in [('avant',max,'max',530,570),('pendant',max,'max',570,675),('haut',max,'max',675,760),('creux',min,'min',570,675)]:
  meas=float(re.search('^'+name+r': [^=\n]*?=\s*([-+.\deE]+)',log,re.M).group(1))
  assert abs(meas-fn(x['V(esp)_'+tag] for x in rows[start:end]))<.001
 save(stem,rows)
 return rows[530:]
def limits(w,ma,case,kind):
 assert [int(r['debut_us']) for r in w]==list(range(530,760))
 for phase,a,b in [('avant',530,570),('pointe',570,675),('apres',675,760)]:
  data=w[a-530:b-530]
  hi=max(float(x['V(esp)_max']) for x in data)
  lo=min(float(x['V(esp)_min']) for x in data)
  mh=-23.792+750*(3.465-hi)
  def count(m):return sum(-23.792+750*(3.465-float(x['V(esp)_max']))<m for x in data)
  yield dict(pont=kind,mA=ma,source=case,phase=phase,Vmin=lo,Vmax=hi,MH95_mV=round(mh,3),tranches=b-a,sous_0=count(0),sous_50=count(50))
original=list(sources())
base=[r for ma,c,w,_ in original for r in limits(w,ma,c,'H07')]
assert len(base)==15 and all(0<=r['sous_0']<=r['sous_50']<=r['tranches'] for r in base)
save('reference',base)
if len(sys.argv)>1:
 out=[]
 for c in map(int,sys.argv[2:]):
  new=extract(Path(sys.argv[1])/f'coin{c}H101.raw',c)
  _,_,w,ref=next(t for t in original if t[0]==858 and t[1]==c)
  other=next(t[3] for t in original if t[0]==858 and t[1]==2-c)
  for x,y in zip(limits(new,858,c,'inverse'),limits(w,858,c,'H07'),strict=True):
   for k in ('Vmin','Vmax'):
    x[k+'_decale']=round(y[k]+other-ref,6)
    x[k+'_erreur_mV']=round(1000*(x[k]-x[k+'_decale']),3)
   out.append(x)
 assert out
 save('comparaison',out)
