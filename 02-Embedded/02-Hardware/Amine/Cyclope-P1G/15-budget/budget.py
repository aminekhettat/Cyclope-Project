import sys,csv,itertools
sys.path.insert(0,'../05-verrou')
from resultats import lire
def save(n,rows):
 with open(n+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
p=lire('profil',288)
d=lire('diffusion',288)
print(p[0])
assert all([a[k]==b[k] for k in ('amb','pont','h','face','ibat')] == [True]*5 for a,b in zip(p,d))
print('ecart',max(abs(a[k]-b[k]) for a,b in zip(p,d) for k in ('faceavant','cellule','carte','facearriere')))
save('profil',p)
limits=[]
for amb,pont in itertools.product(['25','35'],dict.fromkeys(r['pont'] for r in p)):
 a=[r for r in p if r['amb']==amb and r['pont']==pont]
 assert len(a)==36
 def pire(i,k):return max(r[k] for r in a if float(r['ibat'])==i)
 t={i:max(pire(i,k) for k in ('faceavant','facearriere')) for i in sorted(set(float(r['ibat']) for r in a))}
 row=dict(amb_C=amb,pont_K_W=pont,avant250_C=round(pire(.25,'faceavant'),2),pack250_C=round(pire(.25,'cellule'),2))
 for seuil in (40,42,45):
  row[f'mA_max_{seuil}C']=max([round(i*1000) for i in t if t[i]<=seuil],default=0)
 limits.append(row)
save('limites',limits)
with open('../07-usb/chutes.csv') as f:
 R=sum(float(r['mOhm_25um']) for r in csv.DictReader(f,delimiter=';') if r['carte']=='USB' and r['net'] in ('BAT','VSYS'))/1000
assert .074<R<.075
rows=[]
for ko,mbit,hz in itertools.product([10,25,50],[.4,1,2,5,10],[5,10]):
 tx=8*ko/mbit
 duree=40+tx
 # Modèle séquentiel. Les courants sont des hypothèses mesurées côté pack à remplacer.
 if duree*hz>1000:continue
 phases=[(.2,.04*hz),(.32,tx*hz/1000),(.06,1-duree*hz/1000)]
 courant=sum(i*f for i,f in phases)
 pertes=R*sum(i*i*f for i,f in phases)
 rows.append(dict(ko=ko,utile_Mbps=mbit,Hz=hz,ms=round(duree,2),mA=round(1000*courant,2),mW_BAT_SYS=round(pertes*1000,3),mAh_2h_80pct=round(courant*2500,2),h_1200_80pct=round(.96/courant,2)))
save('radio',rows)
