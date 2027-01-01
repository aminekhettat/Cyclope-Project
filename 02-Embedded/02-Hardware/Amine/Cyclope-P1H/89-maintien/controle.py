"""Conserver le budget de phase distinct des garanties capteur et WROOM."""
import csv,itertools
from pathlib import Path
def read(n):
 with open(n+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,rows):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
s=Path('avchH89.log').read_text()
assert 'Total elapsed time:' in s and not any(k in s.lower() for k in ('failed','error:','warning:'))
p=read('broches')
assert len(p)==48 and all(x['TI']==x['IBIS'] for x in p)
assert all(x['attendu']==x['lu'] and x['etat']=='InStock' for x in read('catalogue'))
d=read('courbes');assert len(d)==264
assert [int(x['Écarts']) for x in read('drc')]==[0,0]
def group(i,port,r):
 g=[x for x in d if x['Cas']==str(i) and x['Port']==port and x['R_ohm']==str(r)]
 assert len(g)==len({(x['Ligne'],x['Front']) for x in g})==22
 return g
rows=[];budgets=[]
for k in range(3):
 for port,rs in [('A',0),('B',0),('B',22),('B',47)]:
  g=group(k,port,rs)
  rows.append(dict(cas=k,port=port,R=rs,Vmin=min(float(x['Min_V']) for x in g),Vmax=max(float(x['Max_V']) for x in g),fronts_multiples=sum(bool(int(x['Inversions'])) for x in g),hors_limite=len({x['Ligne'] for x in g if int(x['Hors_bornes'])}),max_ns=max(float(x['Fin_ns']) for x in g)))
 for r in [0,22,47]:
  g=group(k,'A',0)+group(k,'B',r)
  bad=any(int(x['Inversions']) or int(x['Hors_bornes']) for x in g)
  for mhz in [12,24,40]:
   # Ignore any early delay credit except minimum tpd. Include B edge even though TI measures to VCCO/2.
   lag=sum(max(float(x['Fin_ns']) for x in g if x['Port']==port) for port in 'AB')
   budgets.append(dict(cas=k,R=r,MHz=mhz,cout_ns=round(lag+3.2+.03,4),reste_ns=round(500/mhz-lag-3.2-.03,4),alerte_electrique=bad))
save('bilan',rows);save('timing',budgets)
power=[]
for mhz,activity,cl in itertools.product([12,24,40],[1,5,11],[8,15]):
 ia=1*1.5*mhz*activity/1000
 ib=(16+cl)*3.3*mhz*activity/1000
 power.append(dict(MHz=mhz,voies_equivalentes=activity,pF=cl,mA_A=round(ia,4),mA_B=round(ib,4),mW=round(ia*1.5+ib*3.3,4)))
save('puissance',power)
assert 'Total elapsed time:' in Path('driveH89.log').read_text()
data=read('drive')
assert len(data)==110
summary=[]
for i,r in enumerate([20,35,47,65,85]):
 g=[x for x in data if int(x['R_ohm'])==r]
 assert len(g)==len({(x['Ligne'],x['Front']) for x in g})==22
 assert all(int(x['Cas'])==i for x in g)
 delay=max(float(x['Fin_ns']) for x in g)
 summary.append(dict(Rsource_ohm=r,Vmin=min(float(x['Min_V']) for x in g),Vmax=max(float(x['Max_V']) for x in g),inversions=sum(bool(int(x['Inversions'])) for x in g),hors_limite=len({x['Ligne'] for x in g if int(x['Hors_bornes'])}),max_ns=delay,reste_40MHz_B22_ns=round(12.5-delay-3.23-max(float(x['Fin_ns']) for x in group(2,'B',22)),4)))
save('source',summary)
for bench in ('avch','drive','defaut','reseaux'):
 log=Path(bench+'H89.log').read_text().lower()
 assert 'total elapsed time:' in log and not any(k in log for k in ('failed','error:','warning:'))
assert len(read('defaut'))==10
assert [x['cas'] for x in read('defaut') if x['premier_exces_us']]==['a','k']
assert [int(x['Écarts']) for x in read('drc-reseau')]==[0,4]
assert [int(x['Nombre']) for x in read('kicad')]==[10,0,0,0]
c=read('couplage')
assert len(c)==264
res=[]
for idx in range(4):
 g=[x for x in c if int(x['cas'])==idx]
 assert len(g)==len({(x['motif'],x['ligne']) for x in g})==66
 assert sum(x['etat'][0]==x['etat'][1] for x in g)==22
 res.append(dict(cas=idx,Vmin=min(float(x['min_V']) for x in g),Vmax=max(float(x['max_V']) for x in g),bruit_mV=max(float(x['bruit_mV']) for x in g if x['bruit_mV']),retard_ns=max(float(x['fin_ns']) for x in g if x['fin_ns']),alertes=sum(int(x['alerte']) for x in g)))
save('synthese',res)
