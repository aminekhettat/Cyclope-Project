"""Changer uniquement la valeur de R95 dans les équations, à tolérance relative égale."""
from pathlib import Path
import os,sys,math
root=Path.cwd()
os.chdir('../174-horloge')
sys.path.insert(0,str(Path.cwd()))
import modele174 as m
ref=m.read('Grille.csv')
bom=m.read('../154-chgled/BOM.csv')
assert [r['Repere'] for r in bom if r['JLCPCB']=='C11702']==['R34','R40','R95']
vals=m.read('../182-couloir/182-V33-0.11.csv')
z33={i['Port']:{j['Port']:float(i[j['Port']])/1000 for j in vals} for i in vals}
orig=m.matrix
m.matrix=lambda net,rev,fine:z33 if net=='V33' else orig(net,rev,fine)
m.new['AL1','io']=float(m.read('../182-couloir/AL1-0.02.csv')[0]['R_mOhm'])/1000
cible=m.read('../182-couloir/Marges.csv')
rows=[];summary=[];off=[]
for ohm,code in [(1000,'C11702'),(2200,'C25879'),(4700,'C25900'),(10000,'C25744')]:
 assert any(t['JLCPCB']==code and '0402' in t['Empreinte'] for t in bom)
 lot=[]
 for i,z in enumerate(ref):
  x,p,act,cl,tx=[float(z[k]) for k in ('XCLK','PCLK','Activite','Charge_pF','TX')]
  bus=z['Bus']
  a,b,pull,r95=m.courants(x,p,act,cl,bus)
  rr=r95*1000/ohm;a['U161']+=rr-r95
  v=m.point(a,b,pull,rr,bus=='ACK',int(tx))
  mar=1000*(v[6]-2.705)-40*v[13]
  if ohm==1000:assert abs(mar-float(cible[i]['Marge40_mV']))<1e-7
  lot.append([ohm,*list(z.values())[:6],rr*1000,v[0]*1000,v[12],mar,mar-40*v[13]])
 rows.extend(lot)
 summary.append([ohm,code,rr*1000,rr*2800,min(t[-3] for t in lot),min(t[-2] for t in lot),sum(t[-2]>=0 for t in lot),sum(t[-1]>=0 for t in lot)])
 for cap in (8,15,30,75):
  for ua in (2,10,20,50,100):
   r=1.01*(ohm+22)
   end=r*ua*1e-6
   delay=r*cap*.001*math.log((2.884-end)/(.3-end)) if end<.3 else 'jamais'
   off.append([ohm,cap,ua,end,delay,3e5/r])
os.chdir(root)
m.emit('Cas','R95 XCLK PCLK Activite Charge_pF TX Bus IR95_mA Ib_mA MaxBoucle_mOhm Garde40_mV Garde80_mV',rows)
m.emit('Bilan','R95 Code I_mA P_mW MaxBoucle_mOhm Min40_mV Passe40 Passe80',summary)
m.emit('Arret','R95 C_pF Fuite_uA Final_V Delai300mV_ns Limite_uA',off)
print(summary)
