"""Vérification des hypothèses et des fenêtres caméra. Python 3 + NumPy."""
import csv,sys,math
from pathlib import Path
import numpy as np
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def get(n,k):
 text=Path(n+'.log').read_text().lower()
 assert not any(w in text for w in ('failed','error:','warning:'))
 return lire(n,k)
def save(n,rows):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
for n,count in [('unitaireH14',6),('referenceH14',16),('datasheetH14',16)]:
 g=get(n,count)
 for r in g:
  v=float(r['supply']);ct=float(r['ct'])*1e12
  assert abs(r['idle'])<.002 and .94*v<r['run']<1.01*v
  if n=='datasheetH14':
   a,b={1.2:(150,.95),1.8:(100,1.2),3.6:(65,1.6),5:(55,1.8)}[v]
   r['typ_us']=a if ct<1 else b*ct
   r['ratio']=r['rise']*1e6/r['typ_us']
 save(n,g)
print('Temps de montée modèle / typique TI',min(t['ratio'] for t in g),max(t['ratio'] for t in g))
a=get('adcH14',180)
for r in a:
 v=float(r['source']);e=int(r['edge']);p=float(r['precision'])*(-1 if e<3 else 1)
 t,b=15000*(1-p),10000*(1+p)
 dc=v*b/(t+b)-(-1,0,1)[e%3]*1e-6*t*b/(t+b)
 conv=[r['hold'+str(i)] for i in range(1,5)]
 r['gain_min']=(min(conv)*.995-.010)/.4
 r['gain_max']=(max(conv)*1.005+.010)/.4
 r['dc']=dc;r['disp_mV']=1000*(max(conv)-min(conv))
 assert abs(dc-conv[-1])<.001
 r['est_min']=(min(conv)-.010)/.4
 r['est_max']=(max(conv)+.010)/.4
 r['stable']=int(r['disp_mV']<=5)
save('adcH14',a)
for tol in (.01,.001):
 for v in (1.4,1.5,1.6,2.8,3.5):
  g=[r for r in a if float(r['source'])==v and float(r['precision'])==tol]
  print(tol,v,'estimation V',round(min(r['est_min'] for r in g),4),round(max(r['est_max'] for r in g),4),'dispersion max mV',round(max(r['disp_mV'] for r in g),3))
b=get('isoH14',18)
save('isoH14',b)
for j in ('0','1'):
 g=[r for r in b if r['protection']==j]
 print('Isolement',j,'V33 max',max(r['offrail'] for r in g),'ADC max',max(max(r['io'],r['core']) for r in g))
for label,rawpath in zip(('sequenceH14','cinqH14'),sys.argv[1:3],strict=True):
 s=get(label,24)
 raw=Path(rawpath).read_bytes()
 off=raw.index('Binary:\n'.encode('utf-16le'))+16
 h=raw[:off].decode('utf-16le')
 names=[l.split()[1] for l in h.split('Variables:\n')[1].splitlines() if l.startswith('\t')][1:]
 ar=np.frombuffer(raw,offset=off,dtype=[('t','<f8'),('v','<f4',(len(names),))])
 runs=np.split(ar,np.where(np.diff(np.abs(ar['t']))<0)[0]+1)
 assert len(runs)==24
 for line,data in zip(s,runs):
  t=np.abs(data['t'])*1e3
  assert t[-1]>84.99
  x={n[2:-1]:data['v'][:,i]*(1 if n.startswith('V') else -1000) for i,n in enumerate(names)}
  j=int(line['scene']);e=int(line['edge'])
  def event(q):
   ii=np.flatnonzero(q)
   return float(t[ii[0]]) if ii.size else -1.
  def first(n):return event(x[n]>.5)
  def stop(n):return event((x[n]<.5)&(t>40))
  issues=[]
  line['cas']=['normal','eFuse 3,5 V inhibée','ROM vierge inhibée','perte I2C inhibée avant départ','coupure brutale','arrêt avant requête','creux radio imposé','ADC figé et cœur bas'][j]
  for rail,low,high in [('io',2.6,3),('ana',2.6,3),('core',1.425,1.575)]:
   q=x[rail];pre=x[dict(io='preio',ana='prea',core='pred')[rail]]
   bad=np.flatnonzero((t<28)&((q<low)|(q>high)|(abs(q-pre)>.02*pre)))
   ts=event((t>t[bad[-1]])&(t<28)&(q>=low))
   te=event((t>40)&(q<.1))
   line['stable_'+rail]=ts;line['off_'+rail]=te
   if j in (1,2,3):
    if max(q)>.1:issues.append('départ')
   else:
    if ts<0 or max(q)>high or np.any((q<low)&(t>=ts)&(t<stop('rst'))):issues.append(rail)
  if j not in (1,2,3):
   io,ana,core=[line['stable_'+k] for k in ('io','ana','core')]
   pwd=event(x['pwd']<.5)
   if not 0<io<ana<core or pwd-core<5 or first('rst')-pwd<1:issues.append('ordre démarrage')
   if first('sccb')-first('clk')<2 or first('sccb')-first('rst')<20 or first('sccb')>min(stop('rst'),stop('clk')):issues.append('accès SCCB')
   if not 0<line['off_core']<line['off_ana']<line['off_io'] or max(stop('clk'),stop('rst'))>stop('endv'):issues.append('ordre arrêt')
  line['ecarts']=', '.join(issues) or 'aucun'
  if j in (0,4,6,7) and e==0 and label=='sequenceH14':
   rows=[dict(ms=round(float(t[k]),6),**{n:round(float(u[k]),6) for n,u in x.items()}) for k in np.unique(np.searchsorted(t,np.arange(0,84.99,.05)))]
   save('trace'+str(j),rows)
 save(label,s)
 for j in range(8):
  g=[r for r in s if int(r['scene'])==j]
  print(label,j,g[0]['cas'],[r['ecarts'] for r in g])
for n,count in [('commandeH14',36),('clampH14',16),('externeH14',48)]:
 g=get(n,count)
 save(n,g)
 if n=='externeH14':
  for profile in ('3','5'):
   a=[r for r in g if r['profile']==profile]
   print(profile,'MP minima AVDD DVDD DOVDD puis pertes maximales W',*[min(r[k] for r in a) for k in ('analog','digital','logic')],max(r['diss'] for r in a))
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="780" viewBox="0 0 1000 780"><rect width="100%" height="100%" fill="white"/><g font-family="sans-serif" font-size="14" fill="#152843">']
for j,cas in enumerate(('Normal','Perte brutale','Creux radio','ADC figé')):
 with open('trace'+str((0,4,6,7)[j])+'.csv') as f:rows=list(csv.DictReader(f,delimiter=';'))
 b=42+190*j
 svg.append(f'<text x="12" y="{b-18}" font-weight="bold">{cas} · DVDD (V) en bleu, limite 1,425 V en rouge</text>')
 for m in range(0,81,10):
  x=108+10*m
  svg.append(f'<path d="M{x} {b}v128" stroke="#ddd"/><text x="{x}" y="{b+146}">{m} ms</text>')
 svg.append(f'<path d="M108 {b+60-35*1.425}h850" stroke="#cb3023" stroke-dasharray="4 4"/>')
 for k,y,scale in [('core',60,35),('clk',84,14),('rst',106,14),('sccb',128,14)]:
  pts=' '.join(f"{108+10*float(r['ms']):.2f},{b+y-scale*float(r[k]):.2f}" for r in rows)
  svg.append(f'<text x="12" y="{b+y}">{k}</text><polyline points="{pts}" stroke="#14518D" stroke-width="1.5" fill="none"/>')
Path('chronos.svg').write_text('\n'.join(svg+['</g></svg>\n']))
