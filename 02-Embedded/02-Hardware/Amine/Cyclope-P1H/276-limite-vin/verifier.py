"""Confronter les sondages au solveur LTspice et aux extrema temporels."""
from calcul import *
import re,hashlib
log=Path('Coupure.txt').read_text()
assert hashlib.sha256(Path('Coupure.cir').read_bytes()).hexdigest()==log.splitlines()[0]
raw=dict(re.findall(r'^pic(\d+): .*?=([-+0-9.eE]+)',log,re.M))
check=[]
for r in m.read('Attendus.csv'):
 v=float(raw[r['Id']])
 check.append([*r.values(),v,1e6*(v-float(r['VIN_V']))])
assert len(check)==len(raw)==6 and max(abs(r[-1]) for r in check)<110
m.save('Accord','Id Carte ESR7_ohm Instant_ns VIN_V LTspice_V Delta_uV',check)
rows=m.read('ESR.csv')
assert len(rows)==2160 and min(float(r['VIN_V']) for r in rows)>5.5
ref={(r['Carte'],float(r['Cport_pF'])):float(r['Max_V']) for r in m.read('../274-amortissement/Demarrage.csv') if r['Maille']=='fin' and float(r['Descente_ns'])==5}
obj=m.read('Objectifs.csv')
res=[];tab=[]
for k in net:
 print(k,min(float(r['VIN_V']) for r in rows if r['Carte']==k))
 for key in ['Cuivre','Front']:
  subset=[float(r['Seuil']) for r in obj if r['Carte']==k and r['Parametre']==key and r['Limite_V']=='5.5']
  assert len(subset)==5
  print(key,min(subset),max(subset))
 for scale,fall in [(s,5) for s in (1,.8,.7,.6,.55,.5,.45,.4,.35)]+[(1,t) for t in (6,7,8,9,10,12,15,20)]:
  def coeff(name,c):
   assert name.endswith(k)
   return system(k,c*1000,scale=scale)[0],np.eye(10)[7]
  m.coefficients=coeff
  for cp in [10,50,100,300,500]:
   a=m.pulse(k,4.4,cp,fall,.01)
   b=m.pulse(k,4.4,cp,fall,.005)
   v,l,t=first(k,cp,4.4,fall,scale=scale)
   if scale==1 and fall==5:assert abs(b[2]-ref[k,cp])<.001
   assert v<b[2]+.001
   res.append([k,scale,fall,cp,l,v,*b,1000*max(abs(x-y) for x,y in zip(a[1:3],b[1:3]))])
  worst=max(res[-5:],key=lambda r:r[8])
  tab.append([k,scale,fall,worst[3],l,worst[8],1000*(5.5-worst[8])])
 print([(x[1],x[2],round(x[5],4)) for x in tab[-17:]])
print('convergence mV',max(x[-1] for x in res))
assert len(res)==255
m.save('Cretes','Carte Facteur Descente_ns Cport_pF Leq_nH Sondage_V Montee_ns Min_V Max_V Instant_ns Ecart_mV',res)
m.save('Limites','Carte Facteur Descente_ns Cport_pF Leq_nH Max_V Marge55_mV',tab)
