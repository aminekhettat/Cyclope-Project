import sys,csv,math,itertools,re
from pathlib import Path
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def save(n,a):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
def spread(rows,k):
 return '…'.join(str(round(fun(x[k] for x in rows),5)) for fun in (min,max))
a=lire('pontH07',72)
for t in a:
 b,i=int(t['bridge']),int(t['tol'])
 h=(511000 if not b else 56000)*(1.01 if i&4 else .99)
 l=(91000 if not b else 10000)*(1+(1 if i&2 else -1)*(.01 if b==2 else .001))
 ref=.505 if i&1 else .495
 assert abs(t['output']-ref*(1+h/l)-float(t['bias'])*h)<1e-5
 t['uA']=1e6*t['current']
 assert abs(t['remote']-t['output']+.858*.08)<1e-6
save('pontH07',a)
for b in range(3):
 x=[t for t in a if int(t['bridge'])==b]
 print('Pont',b,'V33',spread(x,'output'),'ESP',spread(x,'remote'),'µA',spread(x,'uA'))
c=lire('frontH07',144)
for x in c:
 x['pont']=int(x['choice'])//2
 x['dans_plage']=int(x['minimum']>=3 and x['maximum']<=3.6)
 x['hors_plage_sans_seuil_bas']=int(x['minimum']<3 and x['feedback']>.9*3.3)
save('frontH07',c)
for b in range(3):
 x=[t for t in c if t['pont']==b]
 print('Fronts',b,'sur',len(x),'dans plage',sum(t['dans_plage'] for t in x),'hors plage sans franchir 2,97',sum(t['hors_plage_sans_seuil_bas'] for t in x))
 for tau in sorted(set(float(t['tau']) for t in x)):
  v=[t for t in x if float(t['tau'])==tau]
  caps=[cap for cap in sorted(set(float(t['cap']) for t in v)) if all(t['dans_plage'] for t in v if float(t['cap'])>=cap)]
  print(round(tau*1e6),'µs, capacité minimale commune testée (µF)',round(caps[0]*1e6) if caps else 'aucune')
# En élévation de tension seulement, équations §10.2.2.2
rows=[]
for arch,v,r,i,eta,L,f in itertools.product('RAB',[3.1,3.32,3.7],[.12,.22,.4],[.52,.858],[.8,.9],[376,470],[1.68,2.1]):
 rt=r+.07+(.015 if arch=='B' else .05)
 p=i*3.43/eta
 vin=(v+math.sqrt(v*v-4*rt*p))/2
 if vin>=3.43:continue
 duty=1-vin/3.43
 ripple=vin*duty/(L*f*.001)
 avg=p/vin;peak=avg+ripple*.5
 rows.append(dict(arch=arch,ocv=v,r=r,i=i,eta=eta,nH=L,MHz=f,vin=vin,avg=avg,ripple=ripple,peak=peak,besoin=peak*1.2,pertes_mW=(avg*avg+ripple*ripple/12)*40,sys_valide=int(vin>3.116)))
save('bobine',rows)
for ok in (0,1):
 v=[t for t in rows if t['sys_valide']==ok]
 print('SYS valide',ok,len(v),'VIN',spread(v,'vin'),'Ipic',spread(v,'peak'),'Isat recommandé',spread(v,'besoin'),'pertes mW',spread(v,'pertes_mW'))
s=Path('fabricantH07.log').read_text()
m={k:float(v) for k,v in re.findall(r'^(\w+): [^=]+?=([0-9.e+-]+) ',s,re.M)}
print('TI essai initial',m['creux'],m['haut'],m['bobine'],m['sortie']/m['entree'])
if Path('extremesH07.log').exists():
 a=lire('extremesH07',3)
 for t in a:
  t['ratio']=t['sortie']/t['entree']
  print('TI extrême',t['test'],*[round(t[k],5) for k in ('vinbas','creux','haut','bobine','pgmin','ratio')])
 save('extremesH07',a)
a=lire('resetH07',60)
save('resetH07',a)
for d in range(4):
 for c in (1e-10,1e-8,1e-6):
  v=[t for t in a if int(t['detection'])==d and float(t['capacitance'])==c]
  assert len(v)==5
  print('Reset',d,c,'marges µs pour chute 20/100/500/2000/10000 µs',*[round(1e6*t['margin'],2) for t in sorted(v,key=lambda x:float(x['fall']))])
a=lire('avddH07',48)
save('avddH07',a)
for j in range(4):
 for d in (.05,.15,.2,.25):
  x=[t for t in a if float(t['dropout'])==d]
  assert len(x)==12
  print('ALDO hypothèse',j,d,'V, creux',spread(x,'low'+str(j)),'hors plage sur 12',sum(r['low'+str(j)]<2.6 for r in x),'durée max µs',round(1e6*max(r['time'+str(j)] for r in x),3))
