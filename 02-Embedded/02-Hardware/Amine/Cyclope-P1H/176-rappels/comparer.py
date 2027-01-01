"""Croiser les essais SCCB H85 avec la charge DOVDD H174. Inchangé sur carte."""
from pathlib import Path
import os,sys
here=Path.cwd()
os.chdir('../174-horloge')
sys.path.insert(0,str(Path.cwd()))
from modele174 import *
from itertools import product
caps=(35,75,120)
valeurs=(1000,1500,2200,3300)
fronts=read('../85-ov3660/od.csv')
grid=read('Grille.csv')
bom=read('../154-chgled/BOM.csv')
codes={}
for r in bom:
 if r['Repere'].startswith('R'):
  for ohm in valeurs:
   if r['Valeur']=={1000:'1k',1500:'1k5',2200:'2k2',3300:'3k3'}[ohm]:codes[ohm]=r['JLCPCB']
assert codes[1500]=='C25867' and codes[2200]=='C25879'
tr={}
for ohm,cap in product(valeurs,caps):
 z=[r for r in fronts if r['line'] in ['scl','sda'] and int(r['R_ohm'])==ohm and int(r['C_pF'])==cap]
 assert sorted(r['line'] for r in z)==['scl','sda']
 tr[ohm,cap]=max(max(float(r[k]) for k in ('tr_ns','tf_ns')) for r in z)
 assert all(r['front_300ns']==str(tr[ohm,cap]<=300) for r in z)
contacts=[]
for ohm in valeurs:
 for r in grid:
  if r['Bus']!='ACK':continue
  x,p,act,cl,tx=[float(r[q]) for q in ('XCLK','PCLK','Activite','Charge_pF','TX')]
  a,b,pull,r95=courants(x,p,act,cl,'ACK')
  pull['R24']=pull['R25']=2.716/(ohm*.99)
  y=point(a,b,pull,r95,True,tx)
  if ohm==1500:assert abs(y[12]-float(r['MaxFPC_mOhm']))<1e-6
  slope=.0128+.080/2+pull['R25']/2
  maxr=(y[6]-2.705)*500/slope
  contacts.append([ohm,x,p,act,cl,tx,sum(pull.values())*1000,maxr,1000*(y[6]-2.705)-40*y[13],1000*(y[6]-2.705)-80*y[13]])
os.chdir(here)
emit('Courants','R_ohm XCLK PCLK Activite Charge_pF TX Tirages_mA Branche_chaude_max_mOhm Marge40_mV Marge80_mV',contacts)
rows=[]
for ohm,cap in product(valeurs,caps):
 z=[r for r in contacts if r[0]==ohm]
 assert len(z)==48
 vals=[sum(r[i]>=0 for r in z) for i in [-2,-1]]
 best=min(r[-3] for r in z)
 rows.append([ohm,codes.get(ohm,'absent'),cap,tr[ohm,cap],300-tr[ohm,cap],2884/(.99*ohm),best,*vals,*[n if tr[ohm,cap]<=300 else 0 for n in vals]])
 print(ohm,cap,round(best,3),round(tr[ohm,cap],2),vals)
emit('Arbitrage','R_ohm Code_existant C_pF Front_ns Marge300_ns Imax_par_ligne_mA Plafond_pire_mOhm CC40 CC80 Avec_front40 Avec_front80',rows)
def rise(ohm,cap):
 r=1.01*ohm
 hi=2.716-r*1e-6
 return r*cap*.001*c.math.log((hi-.1*2.716)/(hi-.9*2.716))
assert max(abs(rise(r,v)-t) for (r,v),t in tr.items())<3
def racine(lo,hi,ok):
 assert not ok(lo) and ok(hi)
 for _ in range(24):
  med=(lo+hi)/2
  if ok(med):hi=med
  else:lo=med
 return hi
def plafond(cap):
 return racine(200,15000,lambda r:rise(r,cap)>=300)
def passe(r,loop):
 pull['R24']=pull['R25']=2.716/(r*.99)
 y=point(a,b,pull,r95,True,tx)
 return y[12]>=loop
seuils=[]
for z in grid:
 if z['Bus']!='ACK':continue
 x,p,act,cl,tx=[float(z[q]) for q in ('XCLK','PCLK','Activite','Charge_pF','TX')]
 a,b,pull,r95=courants(x,p,act,cl,'ACK')
 for loop in [40,80]:
  limit=racine(900,1e8,lambda r:passe(r,loop)) if passe(1e8,loop) else None
  seuils.append([x,p,act,cl,tx,loop,limit,300/rise(limit,1) if limit else None])
emit('Seuils','XCLK PCLK Activite Charge_pF TX Boucle_mOhm Rmin_ohm Cmax_pF',seuils)
print('RC',*[plafond(t) for t in caps])
for loop in (40,80):
 z=[r[-2] for r in seuils if r[5]==loop and r[-2]]
 print(loop,len(z),max(z,default=None))
