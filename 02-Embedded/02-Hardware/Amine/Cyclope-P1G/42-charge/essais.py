import sys,csv,math
sys.path.insert(0,'../05-verrou')
from resultats import lire
def save(n,rows):
 with open(n+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
a=lire('reglage42',162)
for r in a:
 rev=int(r['rev']);f=float(r['fuite'])
 def eq(x):return 1/(1/(x*float(r['tol']))+1/f)
 assert math.isclose(r['hours'],10*eq([67000,68000][rev])*float(r['kt'])/3600000,rel_tol=1e-5)
 assert math.isclose(r['amps'],float(r['ki'])/eq([3200,3300][rev]),rel_tol=1e-5)
for rev in (0,1):
 for wet in (1e12,1e6,1e5):
  sub=[r for r in a if int(r['rev'])==rev and float(r['fuite'])==wet]
  assert len(sub)==27
  print(rev,wet,*[round(op(r[x] for r in sub),5) for x in ('amps','hours') for op in (min,max)])
save('reglage42',a)
s=lire('statut42',144)
for r in s:
 v=float(r['vdd'])
 r.update(actif=int(max(r['chlo'],r['pglo'])<=.4 and r['enhi']>=1.4))
 for key,t in [('1','1'),('10','hi')]:
  r['retour'+key]=int(min(r['ch'+t],r['pg'+t])>=.75*v and r['en'+('lo' if t=='hi' else '1')]<=.4)
for wet in (1e12,1e6,1e5,1e4):
 sub=[r for r in s if float(r['wet'])==wet]
 assert len(sub)==36
 print(wet,*[sum(r[x] for r in sub) for x in ('actif','retour1','retour10')],max(r['enlo'] for r in sub))
save('statut42',s)
