"""Comparer la commande physique aux deux sorties existantes de U601."""
from pathlib import Path
import math,csv,re
from autorisation import cases
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def values(name,count):
 s=Path(name+'H105.log').read_text()
 assert 'Total elapsed time:' in s and 'failed' not in s.lower()
 d={k:float(x) for k,x in re.findall(r'^(\w+): [^=\n]*?=\s*([-+.\deE]+)',s,re.M)}
 for k,t in re.findall(r'^(\w+): [^\n]+ AT ([-+.\deE]+)',s,re.M):d[k]=float(t)
 assert len(d)==count,len(d)
 return d
v=values('oe',432)
rows=[]
for x in cases():
 j=x['j']
 def get(n):return v[n+str(j)]
 up=x['coin']=='haut';direct=x['oe']=='RESETB'
 src=2.884 if up else 2.7
 R=1/(1/x['r']+1/(1e4 if up else 1e5))
 I=(-.3 if up else 6)*1e-6 if direct else 0
 vh=src-I*R
 vl=vh*x['ron']/(x['ron']+R)
 assert abs(get('low')-vl)<.0001
 assert abs(get('high')-vh)<.003
 if direct:
  tau=R*(x['c']+10.5)*.001
  delay=tau*math.log((vh-vl)/(vh-1.08))
  assert abs((get('on')-3.0005e-6)*1e9-delay)<1
 rows.append(dict(**x,RESET_bas=round(get('low'),6),RESET_haut=round(get('high'),6),
  OE_premier=round(get('first'),5),OE_second=round(get('second'),5),OE_arret=round(get('stop'),5),
  avance_ns=round((get('rh')-get('on'))*1e9,3),
  apres_GPIO12_ns=round((get('off')-5e-6)*1e9+48,3),
  apres_reset_bas_ns=round((get('off')-get('rl'))*1e9+48,3)))
save('delais',rows)
for mode in ('RUN','Q2','RESETB'):
 a=[x for x in rows if x['oe']==mode]
 print(mode,[(k,min(q[k] for q in a),max(q[k] for q in a)) for k in ('avance_ns','apres_GPIO12_ns','apres_reset_bas_ns','RESET_bas','RESET_haut')])
v=values('pertes',168)
ref=list(csv.DictReader(open('../96-inhibition/reprise.csv'),delimiter=';'))
out=[]
for j in range(24):
 a=ref[[0,1,2,3,4,5,12,13,14,15,18,19][j//2]]
 x={n:round(v[n+str(j)],6) for n in ('init','rst','run','retour','clock','arm','apres')}
 assert x['init']>2.6
 assert (x['retour']<.56)==(j%2==1 or a['rail']=='EN')
 out.append(dict(cas=j,rail=a['rail'],fin=a['niveau'],GPIO12_bas=j%2,**x))
save('defauts',out)
for i in [0,1]:
 a=out[i::2]
 print(i,'OE bas, XCLK haut au retour, OE haut après deux fronts',*[sum(test(x) for x in a) for test in (lambda x:x['retour']<.56,lambda x:x['clock']>2,lambda x:x['apres']>2)])
import verrouillage
v=values('arbitre',48)
a=[]
for x in verrouillage.cases():
 j=x['j'];f=x['defaut']
 g=1/1485+1/x['ri']+(.01 if f=='court_100' else 0)
 for step,tag in enumerate(('initial','logiciel','materiel')):
  gd=1/1.666667e6
  if f=='bloque_bas' or (step and f!='ouvert'):gd+=1/65
  if step==2 and x['kill']:gd+=.2
  val=v[tag+str(j)]
  assert abs(val-2.884*g/(g+gd))<.0001
  x[tag]=round(val,6)
 x['I_source_mA']=round(1000*(2.884-val)*g,4)
 x['OE_bas']=int(val<=.56)
 a.append(x)
save('autorite',a)
print('Cas inhibés, courant maximal',sum(x['OE_bas'] for x in a),max(x['I_source_mA'] for x in a))
