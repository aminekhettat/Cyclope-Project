"""Mêmes injections H232 à 70 °C sur chaque nouvelle matrice après remplissage."""
from pathlib import Path
import math,csv
from collections import defaultdict
def read(n):
 with open(n) as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split())
  for l in r:
   assert len(l)==len(h.split())
   w.writerow([round(x,9) if isinstance(x,float) else x for x in l])
base=Path('../232-courant')
data=read('Cuivres.csv')
assert len(data)==68
summary=[];results=[];ind=[]
for n in ('H227','A','B','C'):
 path=Path('../233-boucles') if n=='H227' else Path('test-reports')/n
 bank=read(path/'Banques.csv')
 loops=read(path/'Boucles.csv')
 assert len(loops)==19 and len(bank)==56
 def val(label):
  row,=[r for r in bank if r['Boucle']==label and r['Fraction']=='0.5' and r['Mutuelles']=='1' and float(r['Front_ns']) in (5,10,100,.5) and float(r['Front_ns'])==min(float(t['Front_ns']) for t in bank if t['Boucle']==label)]
  return float(row['Leq_nH'])
 ind.append([n,*[val(k) for k in ('Entree','Sortie','Radio','IO','Analogique','Coeur','XCLK')],float(next(r for r in loops if r['Element']=='L1')['Lfin_nH'])])
 for fab in ('J','P'):
  mats={}
  for r in data:
   if r['Carte']!=n:continue
   net=r['Net']
   root=base if r['Source']=='H227' else Path('test-reports')/r['Source']
   tab=read(sorted(root.glob(f'{fab}-{net}-*-Z.csv'))[0])
   assert max(float(t['Residuel_A']) for t in tab)<1e-7
   mats[net]={a['Port']:{b['Port']:float(a[b['Port']])*1.1965 for b in tab} for a in tab}
  phases=defaultdict(lambda:defaultdict(dict))
  for r in read(base/('Detail-'+fab+'.csv')):
   if r['Coin']=='Chaud' and r['Profil']=='Capture_TX':
    phases[int(r['Phase']),float(r['ms'])][r['Net']][r['Port']]=float(r['A'])
  assert len(phases)==4 and sum(d for j,d in phases)==200
  losses=0;worst=defaultdict(list)
  for (j,d),loads in phases.items():
   def drop(net,p):return sum(mats[net][p][q]*i for q,i in loads[net].items())
   p=sum(i*drop(net,q) for net in loads for q,i in loads[net].items())
   losses+=p*d/200
   for net,port,ret in [('VSYS','buck','buck'),('AVDD','analogique','analogique'),('DVDD','coeur','coeur'),('DOVDD','io','io'),('V33','radio','radio')]:
    a=drop(net,port);g=drop('GND',ret)
    results.append([n,fab,j,d,net,port,loads[net][port],a,g,a+g,p])
    worst[net].append(a+g)
  lx=sum(mats['LX'+i]['bobine'+i]['bobine'+i] for i in '12')
  summary.append([n,fab,losses,lx,lx*1.2912055**2,lx*2.0154385,*[max(worst[x]) for x in ('VSYS','AVDD','DVDD','DOVDD','V33')]])
save('Boucles','Carte Entree_nH Sortie_nH Radio_nH IO_nH Analogique_nH Coeur_nH XCLK_nH L1_nH',ind)
save('Phases','Carte Fab Phase Duree_ms Net Port A Aller_mV Retour_mV Somme_mV P_reseaux_mW',results)
save('Comparaison','Carte Fab Cuivre_mW LX_mOhm LX_mW LX_pic_mV VSYS_mV AVDD_mV DVDD_mV IO_mV WROOM_mV',summary)
assert len(results)==160
assert all(x[2:]==y[2:] for x,y in zip(summary[:2],summary[6:8]))
for a in summary[::2]:print(a[0],[round(x,5) for x in a[2:]])
