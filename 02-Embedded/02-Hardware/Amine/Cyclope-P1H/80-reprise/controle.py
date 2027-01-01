"""Rejeu des enveloppes de seuil et de démarrage, sans accès matériel."""
from pathlib import Path
import math,csv,sys,itertools
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def read(p):
 with open(p+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
def run(n,count):
 s=Path(n+'H80.log').read_text().lower()
 assert 'total elapsed time' in s and not any(k in s for k in ('warning:', 'failed','error:'))
 return lire(n+'H80',count)
pairs=[(10200,2940),(17800,10000),(13700,7680)]
rows=run('retour',48)
for x in rows:
 p=int(x['pick']);d=float(x['d']);e=int(x['corner'])
 a,b=pairs[p];a*=1+d*e;b*=1-d*e
 z=2.048+.016*int(x['pol']) if p else 0
 for v,k,i in zip((1.223,1.116) if e==1 else (1.183,1.076),('stopv','backv'),('istop','iback')):
  assert abs(x[k]-(z+v*(1+a/b)+e*1e-7*a))<2e-6
  assert abs(x[i]-(v/b+e*1e-7))<2e-9
  if p:assert 80e-6<x[i]<.001
 x['fenetre']=5.25<=x['stopv']<=5.50
 x['retour_5']=x['backv']>5
save('seuils',rows)
out=[]
for p,d in itertools.product(range(3),(.001,.0035,.004,.005)):
 g=[x for x in rows if int(x['pick'])==p and float(x['d'])==d]
 assert len(g)==4
 a,b=pairs[p]
 ah,bl=a*(1+d),b*(1-d);al,bh=a*(1-d),b*(1+d)
 z=2.032 if p else 0
 pin=(20-z+al*1e-7)/(1+al/bh)
 item=dict(pont=p,dispersion=d,R17=a,R18=b,coupure_min=min(x['stopv'] for x in g),coupure_max=max(x['stopv'] for x in g),
           retour_min=min(x['backv'] for x in g),retour_max=max(x['backv'] for x in g),OV_20=pin,entree_limite=z+6.5*(1+al/bh)-al*1e-7,
           I_min_uA=1e6*min(x['iback'] for x in g),I_max_uA=1e6*max(x['istop'] for x in g),I_55_uA=1e6*((5.5-z)/((a+b)*(1-d))+1e-7),
           P17_mW=1000*ah*((20-z)/((a+b)*(1-d))+1e-7)**2)
 out.append({k:round(v,6) for k,v in item.items()})
save('bilan',out)
print(*[x for x in out if x['dispersion']==.0035],sep='\n')
# Pannes idéalisées à 5 V et à 20 V. Le seuil mathématique ne décrit pas U2 au-delà de ses limites.
faults=[]
for p in (1,2):
 a,b=pairs[p]
 for vin in (5,20):
  for mode in ('normal','référence ouverte','référence court-circuitée','R17 ouverte','R17 court-circuitée','R18 ouverte','R18 court-circuitée'):
   v=(vin-2.048)*b/(a+b)
   if mode in ('référence ouverte','R17 ouverte','R18 court-circuitée'):v=0
   if mode=='référence court-circuitée':v=vin*b/(a+b)
   if mode=='R17 court-circuitée':v=vin-2.048
   if mode=='R18 ouverte':v=vin # limite haute faute de polarisation de la référence
   faults.append(dict(pont=p,USB5=vin,defaut=mode,OV_V_ideal=round(v,5),hors_absolu=int(v>=6.5),inhibition_OV_possible=int(1.223<=v<6.5)))
save('pannes',faults)
tr=run('choc',64)
for x in tr:
 start,slew,tau,cs,p=[float(x[k]) for k in ('start','slew','tau','cs','pick')]
 a,b=pairs[int(p)];a*=.9965;b*=1.0035
 # Équivalent différentiel de la broche. Intégration exacte entre cassures de pente.
 gain=b/(a+b);tp=cs*a*gain;initial=min(start,2.032)
 v=(start-initial+a*1e-7)*gain;z=initial;mx=v
 t0=0
 for t1 in sorted(set([max(0,(2.032-start)/(20-start)*slew),slew,30e-6])):
  if t1<=t0:continue
  u=start+(20-start)*min(t0/slew,1);s=(20-start)/slew if t0<slew else 0
  z0=min(u,2.032);zs=s if t1<(slew-1e-15) else 0
  c=z-z0+zs*tau
  q0=(u-z0+zs*tau+a*1e-7)*gain
  q1=(s-zs)*gain
  def calc(t):
   e=math.exp(-t/tp)
   return q0+q1*(t-tp)+(v-q0+q1*tp)*e-c*gain*tau/(tau-tp)*(math.exp(-t/tau)-e)
  dt=t1-t0
  # Échantillons logarithmiques et linéaires, y compris les deux bornes.
  mx=max(mx,max(calc(dt*i/1000) for i in range(1001)),max(calc(dt*10**(-i/200)) for i in range(1601)))
  v=calc(dt);z=z0+zs*(dt-tau)+c*math.exp(-dt/tau);t0=t1
 x['Vcalc']=round(mx,6);x['ecart_mV']=round(1000*(mx-x['vmax']),4)
 x['pente_V_us']=round((20-start)*1e-6/slew,3)
 x['hors_pente']=int(x['pente_V_us']>100)
 x['hors_OV']=int(x['vmax']>=6.5)
save('chocs',tr)
print('erreur mV',max(abs(x['ecart_mV']) for x in tr))
for p,s,f in itertools.product((1,2),(0,5),(0,1)):
 g=[x for x in tr if int(x['pick'])==p and int(x['start'])==s and x['hors_pente']==f]
 print(p,s,f,len(g),sum(x['hors_OV'] for x in g),round(max(x['vmax'] for x in g),5))
assert max(abs(x['ecart_mV']) for x in tr)<6
assert all((x['Vcalc']>=6.5)==x['hors_OV'] for x in tr)
assert sum(x['hors_OV'] for x in tr if not x['hors_pente'])==4
assert all(x['fenetre'] and x['retour_5'] for x in rows if int(x['pick']) and float(x['d'])<=.0035)
u=read('usb')
assert {x['Repère'] for x in u if x['Net']=='USB5'}=={'J1','U2','R4','R17','D5','C36','TP10'}
assert {x['Repère'] for x in u if x['Net']=='VBUS'}=={'C4','U1','U2','TP11'}
