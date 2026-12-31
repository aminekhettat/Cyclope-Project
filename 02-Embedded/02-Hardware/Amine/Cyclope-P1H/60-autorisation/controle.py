import csv,sys
from pathlib import Path
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0],delimiter=';',lineterminator='\n')
  w.writeheader()
  w.writerows(rows)
def read(name,n):
 base=name+'H60'
 log=Path(base+'.log').read_text().lower()
 assert 'total elapsed time' in log and not any(s in log for s in ('warning:', 'failed','error:'))
 return lire(base,n)
def levels(r):
 v=2.884 if int(r['corner'])%2 else 2.716
 return .2*v,.8*v
def start(name):
 total=10 if name=='double' else 8
 data=read(name,total*8)
 for r in data:
  lo,hi=levels(r)
  r['avant']=int(max(r['rpre'],r['cpre'])<=lo and r['ppre']>=hi)
  r['tenue']=int(r['rhold']<=lo)
  r['actif']=int(min(r['ractive'],r['cactive'])>=hi and r['pactive']<=lo)
  r['inhibe']=int(max(r['rend'],r['cend'])<=lo and r['pend']>=hi)
 save(name,data)
 for test in range(total):
  rows=[r for r in data if int(r['test'])==test]
  assert len(rows)==8
  yield dict(banc=name,test=test,**{k:sum(r[k] for r in rows) for k in ('avant','tenue','actif','inhibe')})
def stop(name,scenarios):
 data=read(name,scenarios*16)
 for r in data:
  lo,hi=levels(r)
  assert min(r['ir'],r['ic'])>=hi and r['ip']<=lo,r
  assert max(r['fr'],r['fc'])<=lo and r['fp']>=hi
  r['front_ns_V']=round((r['g08']-r['g20'])*1e9/1.2,3)
  t=1255.25 if int(r['fault'])%2 else 805.55
  r['marge_ns']=round(t-(max(r['tr'],r['tp'],r['tc'])-1e-6)*1e9,2)
  r['sans_pwd_ns']=round(t-(max(r['tr'],r['tc'])-1e-6)*1e9,2)
 save(name,data)
 for rp in (1515,2222):
  for fault in range(scenarios):
   rows=[r for r in data if int(r['rp'])==rp and int(r['fault'])==fault]
   assert len(rows)==8
   yield dict(banc=name,rp=rp,defaut=fault,ordre=sum(r['marge_ns']>0 for r in rows),
    marge_ns=min(r['marge_ns'] for r in rows),sans_pwd_ns=min(r['sans_pwd_ns'] for r in rows),
    front_ns_V=max(r['front_ns_V'] for r in rows),min_gpio13=round(min(r['pmin'] for r in rows),4))
if __name__=='__main__':
 save('demarrage',[*start('initial'),*start('front'),*start('double')])
 save('arret',[*stop('perte',6),*stop('chute',4)])
def gate(name):
 data=read(name,64)
 for r in data:
  lo,hi=levels(r)
  assert min(r['ir'],r['ic'])>=hi and r['ip']<=lo,r
  assert max(r['fr'],r['fc'])<=lo and r['fp']>=hi
  t=1255.25 if int(r['fault']) else 805.55
  r['marge_ns']=round(t-(max(r['tr'],r['tp'],r['tc'])-2e-6)*1e9,2)
  r['front_ns_V']=round((r['g08']-r['g20'])*1e9/1.2,3)
 save(name,data)
 for rg in (.1,470,1000,2200):
  rows=[r for r in data if float(r['rg'])==rg]
  assert len(rows)==16
  yield dict(banc=name,rg=rg,ordre=sum(r['marge_ns']>0 for r in rows),
   marge_ns=min(r['marge_ns'] for r in rows),front_ns_V=max(r['front_ns_V'] for r in rows),
   min_gpio13=round(min(r['pmin'] for r in rows),4))
if __name__=='__main__':save('serie',[*gate('grille'),*gate('broche')])
def reprise():
 data=read('reprise',32)
 for r in data:
  lo,hi=levels(r)
  assert r['rst0']>=hi
  r['inhibe']=int(max(r['rend'],r['cend'])<=lo and r['pend']>=hi)
 save('reprise',data)
 for test in range(4):
  rows=[r for r in data if int(r['test'])==test]
  assert len(rows)==8
  yield dict(test=test,inhibe=sum(r['inhibe'] for r in rows),
   gpio13_max_V=max(r['offgpio'] for r in rows),retour_A=max(r['retour'] for r in rows),
   pic_A=max(r['retour_front'] for r in rows))
if __name__=='__main__':save('rearmement',list(reprise()))
