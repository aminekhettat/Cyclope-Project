import csv,itertools,pathlib
cases=[]
def add(nom,eoc=3.2,awg=26,m=.3,cs=22,ci=10,co=33,contact=.06,ri=.08,rfet=.075,ilim=0,tau=10):
    rl=round(contact+2*m*{24:.0842,26:.134,28:.213,30:.339}[awg],6)
    ll=m*1e-6
    eta=.85 if eoc<=3.2 else .90
    cs,ci,co,tau=[x*1e-6 for x in (cs,ci,co,tau)]
    cases.append(dict(id=len(cases)+1,**locals()))
for args in itertools.product([3,3.2,3.7,4.2],[24,26,28,30],[.3,.6],[11,22,33,47]):
    e,a,l,c=args
    add('cuivre',e,a,l,co=c)
for args in itertools.product([11,22,44],[5,10,22],[11,22,33,47]):add('filtrage',3.2,26,.3,*args)
for i in [.1,.5,.9,1.5]:add('USB',3.7,ilim=i)
add('vieillissement',ri=.18,rfet=.12,contact=.15)
add('lent',tau=20)
add('rapide',tau=5)
add('reference',3.7,contact=.1196,rfet=.05,co=47)
with open('cas.csv','w') as f:
 w=csv.DictWriter(f,cases[0]);w.writeheader();w.writerows(cases)
with open('cas.inc','w') as f:
 print('.step param cas 1',len(cases),1,file=f)
 for k in 'eoc cs ci co ri rfet ilim tau rl ll eta'.split():
  print('.param '+k+'=table(cas,'+','.join('%d,%.8g'%(r['id'],r[k]) for r in cases)+')',file=f)
