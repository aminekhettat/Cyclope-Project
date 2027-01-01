"""Intégrale de Neumann régularisée sur polylignes fermées. Coordonnées en mm."""
import numpy as np,math,csv
from scipy.spatial.distance import cdist
from collections import defaultdict
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def write(n,h,rows):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(rows)
def inductance(points,radius,step):
 start=points;end=np.roll(points,-1,axis=0)
 lengths=np.linalg.norm(end-start,axis=1)
 pieces=[np.linspace(x,y,math.ceil(d/step)+1)[:-1] for x,y,d in zip(start,end,lengths) if d>1e-8]
 x=np.concatenate(pieces);y=np.roll(x,-1,axis=0);m=(x+y)/2;dl=y-x
 assert np.linalg.norm(dl.sum(axis=0))<1e-8
 val=0.
 for j in range(0,len(m),128):
  sl=slice(j,j+128)
  val+=np.sum((dl[sl]@dl.T)/np.sqrt(cdist(m[sl],m,'sqeuclidean')+radius**2))
 return val*.1
def circle():
 t=np.arange(1024)*2*np.pi/1024
 pts=np.column_stack([5*np.cos(t),5*np.sin(t),0*t])
 y=inductance(pts,.075,.05)
 check=.4*math.pi*5*(math.log(8*5/.075)-2)
 print(y,check);assert abs(y/check-1)<.001
circle()
paths=defaultdict(lambda:defaultdict(list))
for r in read('Chemins'):
 p=paths[r['Boucle'],r['Composant']][r['Sens']]
 assert len(p)==int(r['Ordre'])
 p.append((float(r['X_mm']),float(r['Y_mm']),int(r['Couche'])))
assert len(paths)==19
caps={r['Repere']:r['Valeur'].replace(' ','').replace('F','') for r in read('../154-chgled/BOM') if r['Repere'].startswith('C')}
profiles={'Entree':(.65,5,50),'Sortie':(.410,5,50),'Radio':(.260,100,50),'IO':(.060,10,5),'Analogique':(.04,10,5),'Coeur':(.1,10,5),'XCLK':(.042933333,.5,5),'Commutation':(.47,5,100)}
def coords(path,h):
 return np.array([[x,y,[0,h,1-h,1][z]] for x,y,z in path])
rows=[];tests=[]
for (label,c),sides in paths.items():
 a,b=sides['aller'],sides['retour']
 line=coords(a+b,.13)
 def length(p):return np.linalg.norm(np.diff(coords(p,.13),axis=0),axis=1).sum()
 estimates=[inductance(coords(a+b,h),r,.05) for h,r in [(.13,.075),(.13,.05),(.13,.125),(.1855,.075)]]
 fine=inductance(line,.075,.025)
 delta=abs(fine/estimates[0]-1)*100
 assert fine>0 and delta<1
 di,tr,budget=profiles[label]
 vias=sum(i[2]!=j[2] for p in (a,b) for i,j in zip(p,p[1:]))
 lmax=budget*tr/(di*1000)
 rows.append([label,c,length(a),length(b),vias,*estimates,fine,delta,di,tr,budget,lmax,1000*fine*di/tr])
 for ramp in [tr,tr*10]:
  for ratio in [1,.5]:
   cap=None if c=='L1' else float(caps[c][:-1])*(.001 if caps[c][-1]=='n' else 1)*ratio
   dl=1000*fine*di/ramp
   dc=di*ramp/(2*cap) if cap else None
   tests.append([label,c,ramp,di,cap,dl,dc,di*20 if cap else None,budget,di*ramp/(2*budget) if cap else None])
 print(label,c,round(fine,3),round(delta,4),round(1000*fine*di/tr,3))
write('Boucles','Boucle Element Aller_mm Retour_mm Transitions L075_nH L050_nH L125_nH L185_nH Lfin_nH Ecart_pct Delta_A Front_ns Budget_mV Lmax_nH Induit_mV',rows)
write('Fronts','Boucle Element Front_ns Delta_A Ceff_uF Induit_mV Charge_rampe_mV ESR20_mV Budget_mV Cmin_uF',tests)
