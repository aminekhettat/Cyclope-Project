"""Relecture numérique des bancs H21. Les seuils de tri ne sont pas une qualification."""
from pathlib import Path
import math,csv,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def save(name,rows):
    with open(name+'.csv','w') as f:
        w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n')
        w.writeheader();w.writerows(rows)
def read(name,n):
    log=Path(name+'.log').read_text().lower()
    assert 'total elapsed time:' in log and not any(t in log for t in ['failed','not found','error:','time step too small']),name
    rows=lire(name,n)
    assert all(math.isfinite(x) for r in rows for x in r.values() if type(x)==float)
    return rows
def span(rows,key,factor=1):
    return [round(factor*fn(t[key] for t in rows),6) for fn in (min,max)]
dc=read('pontH21',72)
ac=read('frontH21',144)
for j in range(3):
    q=[r for r in dc if int(r['bridge'])==j]
    f=[r for r in ac if int(r['choice'])//2==j]
    for r in q:
        i=int(r['tol'])
        rh=(5600 if j else 56000)*(1.01 if i>3 else .99)
        rl=(1000 if j else 10000)*(1+(.01 if j==2 else .001)*(1 if i%4>1 else -1))
        v=.5*(1.01 if i%2 else .99)*(1+rh/rl)+float(r['bias'])*rh
        assert abs(r['output']-v)<1e-5
    for r in f:r['dans_plage']=int(r['minimum']>=3 and r['maximum']<=3.6)
    print('Pont',j,'V',span(q,'output'),'µA',span(q,'current',1e6),'min/max distant',span(f,'minimum')[0],span(f,'maximum')[1],'3 à 3,6 V',sum(r['dans_plage'] for r in f),'/48')
save('pontH21',dc);save('frontH21',ac)
if '--pont' in sys.argv:sys.exit()
loss=read('perteH21',216)
for r in loss:
    r['pg']=['50 Ω','seuil 400 mV','ouvert'][int(r['edge'])//3]
    r['cap_uF']=[20,44,88][int(r['edge'])%3]
    r['injection_uA']=[.6,10.6,30,200][int(r['source'])]
    r['tri']=int(max(r['v2'],r['ce2'])<.3 and r['v10']<.1)
save('perteH21',loss)
for m in range(6):
    q=[r for r in loss if int(r['topology'])==m and r['injection_uA']<=10.6]
    print('Perte',m,sum(r['tri'] for r in q),'/18 max V140 V500 V1 V2 V10 CE2 excès',*[round(max(r[k] for r in q),4) for k in ('v140','v500','v1','v2','v10','ce2','excess')])
    for n in (30,200):
        h=[r for r in loss if int(r['topology'])==m and r['injection_uA']==n]
        print('  stress',n,'µA, V10 max',round(max(r['v10'] for r in h),4))
if '--perte' in sys.argv:sys.exit()
rows=[]
for m in range(6):
    z=read('couple%dH21'%m,48)
    for r in z:
        j=int(r['scene']);i=int(r['edge'])
        t=.65+(.10584,.13926,.17547)[i]
        expected={0:0,1:0,2:1.65-t,3:.89-t,4:0,5:.65+(1.5074,1.9834,2.4991)[i]-t,6:.89-t,7:0}[j]
        r['mode']=m
        r['verrou']=int(abs(r['total']-expected)<.002 and r['pre']<.1 and r['closed']<.1 and r['new']>.9 and (r['user']>.9)==(j in (2,3,5,6)) and (r['incident']>.9)==(j in (2,5)))
        r['rail']=int(r['idle']<.3 and r['residual']<.3 and r['after']>3 and (r['above']>3)==(j in (2,3,5,6)))
        rows.append(r)
    print('Couplage',m,'logique',sum(r['verrou'] for r in z),'rail',sum(r['rail'] for r in z),'/48, PG max mA',round(max(r['peak'] for r in z)*1000,4))
    for j in (2,5):
        h=[r for r in z if int(r['scene'])==j]
        print('scène',j,'V33 résiduel',span(h,'residual'),'MEM',span(h,'mstate'),'DEM',span(h,'demand'),'max CE-V33',round(max(r['injection'] for r in h),4))
save('couplage',rows)
if '--couplage' in sys.argv:sys.exit()
ti=read('puceH21',2)
save('puceH21',ti)
for t in ti:print('TI',t['i'],'creux, haut, crête L, PG µs',round(t['creux'],4),round(t['haut'],4),round(t['bobine'],4),round(t['pgon']*1e6,2))
print('Cas LTspice',sum(map(len,[rows,loss,dc,ac,ti,read('resetH21',72),read('descenteH21',18)])))
