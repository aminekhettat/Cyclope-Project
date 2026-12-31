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
 base=name+'H63'
 log=Path(base+'.log').read_text().lower()
 assert 'total elapsed time' in log and not any(s in log for s in ('warning:', 'failed','error:', 'not found'))
 return lire(base,n)
def table(p):
 with open(p+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
unit=[]
for name,v in [('unitaire',1.5),('sag',2.8)]:
 for i,r in enumerate(read(name,4)):
  assert int(r['test'])==i and abs(r['runv']-v)<.01 and r['runpg']>3 and r['offpg']<.1
  assert abs(r['restart']-(v if i==3 else 0))<.01
  unit.append(r)
save('unites',unit)
margins=[]
for rail,v,i,vmin,vmax in [('D',1.5,.08,1.425,1.575),('IO',2.8,.0128,2.7,3),('A',2.8,.035,2.6,3)]:
 for path in (.08,.294212):
  for vin in (3.094,3.214,3.4):
   low=.97*v-i*path
   margins.append(dict(rail=rail,VIN_V=vin,R_ohm=path,I_A=i,condition_entree=vin>=v+.5,
    minimum_conditionnel_V=round(low,6),marge_basse_mV=round(1000*(low-vmin),3),
    marge_haute_mV=round(1000*(vmax-v*1.03),3),perte_mW=round(1000*path*i*i,4)))
save('marges',margins)
assert len(table('commun'))==12
assert len(table('partiels'))==23 and sum(r['controle']=='REJET' for r in table('partiels'))==15
refs=[r['Repère'] for r in table('serigraphie')]
assert len(refs)==7 and set(refs)=={r['Repère'] for r in table('nomenclature')}
print(len(unit),'cas unitaires,',len(margins),'budgets,',len(refs),'repères')
