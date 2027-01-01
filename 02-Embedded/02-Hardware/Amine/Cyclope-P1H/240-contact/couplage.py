"""Transitoire thermique des cycles H232 pendant 7200 s, sans USB."""
import csv,math
from functools import lru_cache
import numpy as np
from scipy.linalg import expm
def read(n):
 with open('../'+n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,h,rows):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split())
  for r in rows:
   assert len(r)==len(h.split())
   w.writerow([round(float(x),8) if isinstance(x,float) else x for x in r])
plates={r['plaque']:r for r in read('74-masse/reseau') if r['version']=='X5.5'}
def mass(p,key):
 return sum(float(r[key]) for r in read('74-masse/postes') if r['version']=='X5.5' and r['plaque']==p and r['poste'] in ('Plaque avec retour','Interface isolante','Pâte thermique'))
budget=[]
for pack in [23,27]:
 b=max((r for r in read('231-decision/Masse') if int(r['Pack_g'])==pack),key=lambda r:float(r['Total18_g']))
 for p in plates:
  shift=mass(p,'max_modele_g')-mass('compacte','max_modele_g')
  t=float(b['Total18_g'])+shift
  budget.append([pack,p,mass(p,'nom_g'),mass(p,'max_modele_g'),t,50-t,50-t+pack,float(b['Total35_g'])+shift])
assert min(v[4] for v in budget)>50
save('Masse','Pack_g Plaque Kit_nom_g Kit_max_g Total18_g Marge18_g Pack_max18_g Total35_g',budget)
@lru_cache(None)
def network(p,gap):
 r=plates[p]
 m,s,r71,air,r74,r76=[float(r[k]) for k in ('masse','surface','r71','air','r74','r76')]
 G=np.zeros((8,8));B=np.zeros((8,2))
 for i,j,z in [(1,0,14),(2,0,10.8),(3,0,55),(4,1,650),(4,3,40),(5,0,48),(5,3,55),(6,0,55),(6,5,9),(7,1,r71+gap*air),(7,3,150 if m else 1e12),(7,4,r74),(7,6,r76)]:
  v=np.eye(8)[i]-np.eye(8)[j];G+=np.outer(v,v)/z
 B[3,0]=(s/2-.00032)*8;B[4,0]=1/390.625;B[5,0]=s*8*.55/2;B[5,1]=1/65;B[7,0]=1e-12 if m else .01
 G+=np.diag(B.sum(axis=1))
 C=np.array([5,1.4,.15,6,.6,7,21,max(.01,.9*m)])
 assert np.linalg.eigvalsh(G).min()>0
 return G,B,C
def steady(p,gap,air,q):
 G,B,C=network(p,gap)
 limit=np.linalg.solve(G,q+B@[air,34])
 return limit+expm(-7200*G/C[:,None])@(air-limit)
err=[]
for r in read('78-autonomie/mesures'):
 acq,tx,idle,air,gap=[float(r[k]) for k in ('capture_ms','tx_ms','repos_mA','air','lame_mm')]
 P=np.array([.74,3.3*.858/.84,1.184,idle*.0037])
 w=np.array([acq,.1,tx-.1,200-acq-tx])/200
 load=P@w;sq=(P/3.2)**2@w
 t=steady('compacte',int(gap>0),air,[.35*load+.11*sq,.65*load,.05*sq,0,0,0,.4*sq,0])
 err.append(max(abs(t[i]-float(r[n])) for i,n in enumerate(('facade','point','peau','cellule'),3)))
assert len(err)==32 and max(err)<.002
print('H78',max(err))
def cycle(p,gap,air,seq):
 G,B,C=network(p,gap)
 transforms=[]
 for dt,q in seq:
  A=np.zeros((9,9));A[:8,:8]=-G/C[:,None];A[:8,8]=(q+B@[air,34])/C
  transforms.append(expm(A*dt))
 M=np.eye(9)
 for a in transforms:M=a@M
 v=np.linalg.matrix_power(M,35999)@np.r_[[air]*8,1.]
 points=[v]
 for a in transforms:points.append(a@points[-1])
 t=np.array(points)[:,:8]
 assert abs(points[-1][-1]-1)<1e-8
 return t.max(axis=0),np.ptp(t,axis=0),M
out=[];bound=[];times=[]
for fab in ('J','P'):
 data=read('232-courant/Detail-'+fab)
 for corner in ('Nominal','Chaud','Bas','Resistif'):
  batch=[r for r in data if r['Profil']=='Capture_TX' and r['Coin']==corner and r['Net']=='BAT']
  assert len(batch)==4 and sum(float(r['ms']) for r in batch)==200
  seq=[]
  for j,(r,esp) in enumerate(zip(batch,[.005,.095,.355,.355])):
   assert int(r['Phase'])==j
   i=float(r['A']);heat=float(r['Voc_V'])*i;cell=float(r['Cellule_ohm'])*i*i
   pmic=.1*i*i;radio=esp*3.3
   q=np.array([heat-radio-cell-pmic,radio,pmic,0,0,0,cell,0])
   assert min(q)>=0 and abs(q.sum()-heat)<1e-9
   seq.append((float(r['ms'])/1000,q))
  avg=sum(dt*q for dt,q in seq)/.2
  for p in plates:
   for gap in ([0,1] if p!='sans' else [0]):
    for air in (25,35):
     t,ripple,M=cycle(p,gap,air,seq)
     avgtemp=steady(p,gap,air,avg)
     assert max(abs(t-avgtemp))<.03
     out.append([fab,corner,p,.35*gap,air,avg.sum(),*t[:7],max(t[3:6]),max(ripple[3:6]),max(abs(t-avgtemp)),','.join(r['Echec_phase'] for r in batch)])
     # Modèle à puissance moyenne, maintien de 60 ms actifs par image.
     for target in (37.35,35.56):
      # Premier dépassement sur les fins de cycles, y compris si la courbe
      # présente un maximum intermédiaire. Les lectures sont espacées de 200 ms.
      if p=='compacte' and gap==0 and air==35:
       x=np.r_[[air]*8,1.]
       first=None
       for j in range(1,36001):
        x=M@x
        if first is None and max(x[3:6])>target:
         first=j
         times.append([fab,corner,target,j*.2,*x[3:7]])
       assert first is not None
       assert max(abs(x[:8]-np.linalg.matrix_power(M,36000).dot(np.r_[[air]*8,1.])[:8]))<1e-7
      base=steady(p,gap,air,seq[0][1])
      diff=avgtemp-base
      assert min(diff[3:6])>0
      ratios=(target-base[3:6])/diff[3:6]
      k=int(np.argmin(ratios))
      fps=max(0,min(5,5*min(ratios)))
      bound.append([fab,corner,p,.35*gap,air,target,['Face','Point','Peau'][k],fps,max(base[3:6]),max(avgtemp[3:6]),'Repos hors cible' if max(base[3:6])>target else 'Conditionnel'])
assert len(out)==144 and len(bound)==288
save('Franchissement','Fab Coin Cible_C Temps_s Face_C Point_C Peau_C Cellule_C',times)
save('Cycles','Fab Coin Plaque Air_mm Amb_C Puissance_W PCB_C Module_C PMIC_C Face_C Point_C Peau_C Cellule_C Surface_max_C Ondulation_surface_C Ecart_moyenne_C Etat_phases',out)
save('Cadence','Fab Coin Plaque Air_mm Amb_C Cible_C Limite Images_s Repos_C Capture_C Etat',bound)
print('Ecart',max(r[-2] for r in out))
# Borne d'évacuation à température de surface uniforme. Le contact à 34 °C
# peut absorber de la chaleur. Aucun crédit pour la fuite numérique de R7amb.
limits=[]
for air in (25,35):
 for target in (37.35,35.56):
  for p in ('compacte','plan','mince','courte'):
   G,B,C=network(p,0)
   assert abs(B[3:6,0].sum()-(.010937/2)*8*1.55)<1e-10
   ext=B[3:6,0].sum()*(target-air)
   skin=(target-34)/65
   for fab in ('J','P'):
    row,=[r for r in out if r[:5]==[fab,'Chaud',p,0,air]]
    heat=row[5]
    # Intégrale 2 h. Si les trois surfaces ne dépassent jamais la cible,
    # le reste de l'énergie doit être stocké dans les capacités thermiques.
    excess=heat-ext-skin
    residual=excess*7200
    internal=(residual-C[3:6].sum()*(target-air))/(C.sum()-C[3:6].sum())
    delta=excess/(target-air)
    limits.append([fab,p,air,target,heat,ext,skin,ext+skin,excess,residual,internal,delta,delta/8*1e4])
    if air==35:assert excess>0 and internal>30
save('Evacuation','Fab Plaque Amb_C Cible_C W Air_W Contact_W Plafond_W Deficit_W Stock_J Hausse_interne_K G_manquante_W_K Aire_equiv_cm2',limits)
