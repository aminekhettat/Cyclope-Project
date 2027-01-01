"""Contrôles des deux bancs LTspice et du brochage RUT par lecture indépendante de la netlist."""
import csv,math,re,itertools
from pathlib import Path
import xml.etree.ElementTree as ET
def read(n):
 with open(n+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,rows):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def values(name,num):
 log=Path(name+'H95.log').read_text()
 assert 'Total elapsed time' in log and 'failed' not in log.lower()
 v={k:float(x) for k,x in re.findall(r'^(\w+): V\(\w+\)=([-+.\deE]+) at',log,re.M)}
 assert len(v)==num
 return v
h=values('horloge',45)
rows=[]
for r,c in itertools.product((0,1000,4700,10000,100000000),(8,15,30)):
 n=f'r{r}c{c}'
 leak=5e-6
 vo=h['h'+n]
 base=(r+22)*leak
 if r:
  assert abs(vo-(2.8+50*leak)*r/(r+50)-22*leak)<.00001
  for key,t in [('f',100),('l',1000)]:
   assert abs(h[key+n]-(base+(vo-base)*math.exp(-t*1000/(c*(r+22)))))<.003
 else:assert abs(h['f'+n]-.00036)<1e-6
 delay=None if base>=.54 else ((r or 50)+22)*c*.001*math.log((vo-base)/(.54-base))
 rows.append(dict(R_ohm=r,C_pF=c,Vhaut=round(vo,6),V100ns=round(h['f'+n],6),V1us=round(h['l'+n],6),
  t054_ns='' if delay is None else round(delay,3),I_moy_rappel_mA=round(500*(vo-leak*22)/r,5) if r else 0))
save('arret',rows)
rows_clock=rows
v=values('retour',16)
rows=[]
for side,c in [('a',1),('b',16)]:
 for r in (150,1000,4700,100000):
  final=r*30e-6
  for k,t in [('p',1),('q',10)]:
   x=v[k+side+str(r)]
   assert abs(x-final*(-math.expm1(-1000*t/(r*c))))<1e-5
  rows.append(dict(port=side,C_uF=c,R_ohm=r,V1ms=v['p'+side+str(r)],V10ms=v['q'+side+str(r)],
    t100mV_ms='' if final<=.1 else round(-r*c/1000*math.log1p(-.1/final),5)))
save('fuites',rows)
net=ET.parse('nets.xml')
got={(u.get('ref'),int(u.get('pin'))):(u.get('pinfunction'),n.get('name').lstrip('/')) for n in net.findall('.//net') for u in n.findall('node')}
rows=[]
for ref,group in [('U95','D0 D1 D2 D3'),('U96','D4 D5 D6 D7'),('U97','HREF VSYNC PCLK')]:
 signals=group.split()
 expected=['DOVDD']+['A_'+s for s in signals]+(['DRV','GND','XCLK'] if ref=='U97' else ['GND'])+signals[::-1]+['V33','RUN']
 names='VCCA A1 A2 A3 A4 GND B4Y B3Y B2Y B1Y VCCB OE'.split()
 if ref=='U97':names[4],names[6]='A4Y','B4'
 for pin,(name,signal) in enumerate(zip(names,expected,strict=True),1):
  assert got[ref,pin]==(name,signal)
  rows.append(dict(ref=ref,broche=pin,fonction=name,net=signal))
assert len(rows)==36 and len(got)==82
save('broches',rows)
# Budget sur la demi-période, y compris les délais entiers des deux accès.
g=[x for x in read('../65-interface-dvp/fenetres') if x['mode']=='1' and x['MHz']=='12']
assert len(g)==54
loss=max(float(x['stabilisation_ns']) for x in read('../65-interface-dvp/reseau'))
out=[]
for freq in (10,12,24,40):
 for x in g:
  valid=int(x['invalides'])==0 and x['reste_ns']!=''
  margin=float(x['reste_ns'])-500/12+500/freq-loss if valid else None
  out.append(dict(MHz=freq,coin=x['corner'],Rs=x['rs'],V=x['Vsource'],f=x['amplitude'],
   invalides=x['invalides'],reserve_ns=round(margin,4) if valid else '',positif=int(valid and margin>0)))
 a=[x for x in out if x['MHz']==freq]
 print(freq,'MHz',sum(x['positif'] for x in a),len(a),min(x['reserve_ns'] for x in a if x['reserve_ns']!=''))
save('temps',out)
print('45 mesures de coupure, 16 mesures de fuite, 36 broches RUT, 82 broches du banc')
# Sensibilité Cpd typique par voie. Calcul en pF et MHz, consommation propre et charges.
a=[x for x in read('../65-interface-dvp/marges') if int(x['mode'])<2 and float(x['amplitude'])==.90]
assert len(a)==96
print('Marges TXU haut et bas en mV',*[min(float(x[col]) for x in a) for col in ('MH_TXU_mV','ML_TXU_mV')])
out=[]
for xclk,pclk in [(20,10),(24,10),(24,12),(24,24)]:
 for c,activity in itertools.product((8,15,30),(.25,.5)):
  # Dix lignes + une horloge. Activité en cycles complets par période vidéo.
  video=pclk*(1+10*activity)
  ia=(2*video+(13+c)*xclk)*2.8/1000
  ib=((13+10)*video+2*xclk)*3.3/1000
  pull=next(x['I_moy_rappel_mA'] for x in rows_clock if x['R_ohm']==1000 and x['C_pF']==c)
  out.append(dict(XCLK=xclk,PCLK=pclk,charge_pF=c,activite=activity,IA_mA=round(ia+pull,4),
      IB_mA=round(ib,4),total_mW=round(2.8*(ia+pull)+3.3*ib,3)))
save('puissance',out)
