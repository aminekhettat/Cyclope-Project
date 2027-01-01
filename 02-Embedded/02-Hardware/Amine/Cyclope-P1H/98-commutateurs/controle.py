"""Recouper les deux modèles de charge par la solution d’un RC sous rampe."""
import csv,math,re
from pathlib import Path
import generer,demarrage
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def values(name,num):
 log=Path(name+'H98.log').read_text()
 assert 'Total elapsed time' in log and 'failed' not in log.lower()
 v={k:float(x) for k,x in re.findall(r'^(\w+): [^=\n]*?=\s*([-+.\deE]+)',log,re.M)}
 for k,x in re.findall(r'^(\w+): [^\n]+ AT ([-+.\deE]+)',log,re.M):v[k]=float(x)
 assert len(v)==num,(len(v),list(v)[:4])
 return v
v=values('inverse',216)
rows=[]
for x in generer.cases():
 j=x['n'];r=x['R'];c=x['C_uF'];rl=2.8/x['I_A']
 a=1+r/rl;tau=r*c/a
 slope=1.6/x['rampe_us']
 t={'avant':0,'apres':.9995,'actif':x['rampe_us']}[x['coupure']]
 def rev(u):
  return (slope*tau*(-math.expm1(-u/tau))-(2.8-slope*u)*r/rl)/(a*r)
 p=max(0,rev(t))
 # Le maximum continue de décroître après la fin de la rampe.
 n=3000
 q=sum(max(0,rev(t*(k+.5)/n)) for k in range(n))*t/n
 if x['coupure']=='actif' and p>0:
  b=1.2/(rl+r)
  q+=tau*(p-b*math.log1p(p/b))
 peak=max(0,v[f'pic{j}']);charge=v[f'charge{j}']*1e6
 assert abs(p-peak)<.0025,(x,p,peak)
 assert abs(q-charge)<.003,(x,q,charge)
 rows.append(dict(**x,pic_mA=round(peak*1000,4),retour_uC=round(charge,6),
  Vfin=round(v[f'fin{j}'],6),ecart_mA=round(1000*abs(p-peak),6),ecart_nC=round(1000*abs(q-charge),6),
  atteint_typique=int(peak>=.5)))
save('inverse',rows)
print('Erreurs maximales en mA et nC',max(x['ecart_mA'] for x in rows),max(x['ecart_nC'] for x in rows))
for mode in ('actif','avant','apres'):
 for t in (5,50,500):
  a=[x for x in rows if x['coupure']==mode and x['rampe_us']==t]
  print(mode,t,max(x['pic_mA'] for x in a),max(x['retour_uC'] for x in a),sum(x['atteint_typique'] for x in a))
v=values('depart',108)
rows=[]
for x in demarrage.cases():
 j=x['n'];r=x['r'];c=x['c'];rl=2.8/x['load'];s=x['rate']/1000
 a=1+r/rl;tau=r*c/a
 p=(2.8/rl+s*tau/r)/a
 t=10+2.7*a/s+tau
 off=150*rl/(150+rl)*c*math.log(2.8/a/.3)
 pp=v[f'pic{j}'];tt=v[f'haut{j}']*1e6;oo=v[f'bas{j}']*1e6-4000.05
 assert abs(p-pp)<.002 and abs(t-tt)<.1 and abs(off-oo)<.1,(j,p,pp,t,tt,off,oo)
 rows.append(dict(**x,pic_mA=round(1000*pp,3),t270_us=round(tt-10,3),decharge_us=round(oo,3)))
save('depart',rows)
for part in ['16B','16C','17CT']:
 a=[r for r in rows if r['part']==part]
 print(part,max(x['pic_mA'] for x in a),max(x['t270_us'] for x in a),max(x['decharge_us'] for x in a))
import sequence
v=values('sequence',72)
rows=[]
for x in sequence.cases():
 j=x['n']
 io=v[f'ti{j}']*1e6
 av=v[f'ta{j}']*1e6
 for cmd,t,threshold,rl in [(1000,io,2.7,220),(4000,av,2.6,80)]:
  r=x['R']+.08
  a=1+r/rl
  expected=cmd+x['t90_us']-1.125*x['tr_us']+1.25*x['tr_us']*threshold*a/x['V']+r*2/a
  assert abs(t-expected)<.1,(j,expected,t)
 rows.append(dict(**x,IO_us=round(io,3),AV_us=round(av,3),IO_a_4ms=round(v[f'vali{j}'],5),
  AV_a_6ms=round(v[f'vala{j}'],5),IO_avant_AV=int(io<4000),AV_avant_DV=int(av<6000)))
save('sequence',rows)
for part in ['16B','16C','17CT']:
 a=[r for r in rows if r['part']==part]
 print(part,'IO tardif et AV tardif',sum(1-x['IO_avant_AV'] for x in a),sum(1-x['AV_avant_DV'] for x in a))
import ct
a=values('ctseq',32)
b=values('ctdep',24)
rows=[]
for x,y in zip(ct.seq(),ct.dep(),strict=True):
 j=x['n'];io=a[f'ti{j}']*1e6;av=a[f'ta{j}']*1e6
 assert (x['part'],x['tol'])==(y['part'],y['tol'])
 assert abs(1000*b[f'pic{j}']-(35+y['rate']*3.2))<.2
 rows.append(dict(CT_pF=x['part'],facteur=x['tol'],table_V=x['source_table'],IO_us=round(io,3),AV_us=round(av,3),
  marge_IO_us=round(4000-io,3),marge_AV_us=round(6000-av,3),pic_mA=round(1000*b[f'pic{j}'],3)))
save('ct',rows)
