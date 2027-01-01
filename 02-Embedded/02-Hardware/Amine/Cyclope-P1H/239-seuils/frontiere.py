"""Frontière SYS à puissance constante et marges aux bornes des charges, sans USB."""
import os,sys,math
from pathlib import Path
from functools import lru_cache
root=Path.cwd()
os.chdir('../174-horloge')
sys.path.insert(0,str(Path.cwd()))
import modele174 as m
@lru_cache(None)
def matrix(fab,net):
 if fab=='Ref':return m.matrix(net,157,True)
 data=m.read(sorted(Path('../232-courant').glob(f'{fab}-{net}-*-Z.csv'))[0])
 assert max(float(t['Residuel_A']) for t in data)<1e-7
 return {i['Port']:{j['Port']:float(i[j['Port']])*.001 for j in data} for i in data}
modeles={}
points=[]
def run(fab,row):
 x,p,act,cl,tx,bus,cell=list(row.values())[:7]
 tx=int(tx);cell=int(cell)
 a,b,pull,rr=m.courants(float(x),float(p),float(act),float(cl),bus)
 def R(net,t):
  if fab=='Ref':
   key=('BAT156' if net=='BAT' else net,t)
   return m.k*(m.new if key in m.new else m.R)[key]
  return matrix(fab,net)[t][t]*m.k
 def drop(net,amps):return m.drop(matrix(fab,net),amps,m.k)
 av,io,core=.035,.0128,.080
 esp=.355 if tx else .095
 video=sum(b.values());aux=sum(a.values())+sum(pull.values())
 remote=pull['R25'] if bus=='ACK' else 0
 local=sum(pull.values())-remote
 i0=io+aux+av+.000121
 power=3.3*(video+esp+core+.00001)/.84
 ext=cell*.001+.20+R('BAT','pack')
 def losses(i):
  gc=dict(pack=i+i0,buck=i-video+local,radio=esp+local,io=io+remote,coeur=core,
          analogique=av,R95=rr,**{u:a[u]+b.get(u,0) for u in m.logic})
  gc['U161']-=rr
  g=drop('GND',gc)
  assert abs(g['io']-g['coeur']-g['buck'])<1e-8
  sy=drop('VSYS',dict(buck=i,LDO=io+aux+av))
  return (i+i0)*ext+g['pack'],sy['buck']+g['buck'],g,sy
 c0,c1,*_=losses(0);w0,w1,*_=losses(1)
 r0=w0-c0;r1=w1-c1
 def current(u,r):
  assert u>0 and r>0 and u*u>4*r*power
  return 2*power/(u+math.sqrt(u*u-4*r*power))
 # Deux racines de courant distinctes selon le nœud où la tension est imposée.
 lim=current(3.2-c1,r1)
 voc=3.2+c0+lim*r0
 low=current(3.32-c0-c1,r0+r1)
 syslow=3.32-c0-low*r0
 assert (syslow>=3.2)==(3.32>=voc)
 v33=drop('V33',dict(radio=esp,coeur=core,**b))
 vio=drop('DOVDD',dict(io=io,**a,**pull))
 def solve(v):
  # Contrôle indépendant par itération des chutes et de la puissance.
  i=power/3.3
  for _ in range(120):
   pack,ds,g,sy=losses(i)
   system=v-pack
   if abs(i*(system-ds)-power)<1e-12:break
   i=power/(system-ds)
  else:raise ArithmeticError
  return i,system,g,sy
 modeles[fab,cell,tx,x,p,act,cl,bus]=(voc,solve)
 i332,s332,_,_=solve(3.32)
 assert abs(i332-low)<1e-9 and abs(s332-syslow)<1e-9
 i,system,g,sy=solve(voc+1e-6)
 assert 0<system-3.2<2e-6 and abs(i-lim)<1e-6
 def rails(system,g,sy):
  vin=system-sy['LDO']
  assert vin>3.016
  trunk=2.716-(io+aux)*(R('AL1','io')+.175)
  logic=min(trunk-vio[u]-g[u] for u in m.logic)
  flex=.020*m.kf
  io_v=trunk-vio['io']-g['io']-flex*(2*io+core+remote)
  av_v=2.716-av*(R('AL2','analogique')+.175+R('AVDD','analogique')+2*flex)-g['analogique']
  vin_d=3.094-v33['coeur']-.45-core*R('VIN_D','coeur')-g['ldo']
  dv_v=min(1.47,vin_d-.50)-core*R('DVDD','coeur')+g['ldo']-g['coeur']-flex*(2*core+io+remote)
  radio=3.094-v33['radio']-g['radio']
  return vin,io_v,logic,av_v,dv_v,radio
 vin,io_v,logic,av_v,dv_v,radio=rails(system,g,sy)
 if fab!='Ref':
  _,s,g37,sy37=solve(3.70)
  assert s>3.2
  points.append([len(points),fab,cell,tx,x,p,act,cl,bus,s,*rails(s,g37,sy37)])
 if fab=='Ref':
  for key,val in zip('Voc_SYS320_V SYS332_V ALDOIN_V IO_V AV_V DV_V ESP_V'.split(),[voc,syslow,vin,io_v,av_v,dv_v,radio]):
   assert abs(float(row[key])-val)<1e-7,(key,row[key],val)
 guard=min(io_v,logic)-2.705
 return [fab,x,p,act,cl,tx,bus,cell,voc,lim+i0,syslow,vin,io_v,logic,av_v,dv_v,radio,2.716-guard,
         int(syslow>=3.2),int(min(guard,av_v-2.605,dv_v-1.43,radio-3)>=0)]
data=m.read('../206-batterie/Limites.csv')
rows=[run(fab,r) for fab in ('Ref','J','P') for r in data]
assert len(rows)==864
os.chdir(root)
m.emit('Frontiere','Fab XCLK PCLK Activite Charge_pF TX Bus Cell_mOhm Voc_SYS320_V Ibat_A SYS332_V Entree_ALDO_V IO_V Logique_V AV_V DV_V ESP_V AL1_requis_V SYS332_OK Rails_lim_OK',rows)
stats=[]
for fab in ('Ref','J','P'):
 for cell in (140,400):
  for tx in (0,1):
   q=[r for r in rows if (r[0],r[7],r[5])==(fab,cell,tx)]
   assert len(q)==72
   s=[fab,cell,tx,max(r[8] for r in q),max(r[9] for r in q),*[min(r[i] for r in q) for i in range(10,17)],max(r[17] for r in q),sum(r[18] for r in q),sum(r[19] for r in q)]
   stats.append(s)
   print(fab,cell,tx,*[round(v,5) for v in s[3:]])
m.emit('Bilan','Fab Cell_mOhm TX Voc_max_V Ibat_max_A SYS332_min_V ALDOIN_min_V IO_min_V Logique_min_V AV_min_V DV_min_V ESP_min_V AL1_requis_max_V SYS332_OK Rails_lim_OK',stats)
# Au même état de cellule, quel SYS juste avant émission cache une chute sous 3,2 V ?
pairs=[]
for fab in ('Ref','J','P'):
 for cell in (140,400):
  idle={key[3:]:v for key,v in modeles.items() if key[:3]==(fab,cell,0)}
  tx={key[3:]:v for key,v in modeles.items() if key[:3]==(fab,cell,1)}
  assert len(idle)==72 and idle.keys()==tx.keys()
  worst=max(tx,key=lambda k:tx[k][0])
  for key,(_,calc) in idle.items():
   for dest in (key,worst):
    v,check=tx[dest]
    margin=calc(v)[1]
    assert abs(check(v)[1]-3.2)<1e-9 and margin>3.2
    assert calc(v-1e-5)[1]<margin<calc(v+1e-5)[1]
    assert check(v-1e-5)[1]<3.2<check(v+1e-5)[1]
    pairs.append([fab,cell,*key,*dest,v,margin,margin-3.2])
  same=pairs[-144::2];free=pairs[-143::2]
  print(fab,cell,max(r[-2] for r in same),max(r[-2] for r in free))
m.emit('AvantTX','Fab Cell_mOhm XCLK PCLK Activite Charge_pF Bus TX_XCLK TX_PCLK TX_Activite TX_Charge_pF TX_Bus Voc_V SYS_avant_V Chute_V',pairs)

assert len(points)==576
m.emit("Capture","Id Fab Cell_mOhm TX XCLK PCLK Activite Charge_pF Bus SYS_V Entree_ALDO_V IO_V Logique_V AV_V DV_V ESP_V",points)
for r in m.read('../208-rebond/Bilan.csv'):
 lot=[v for v in pairs if v[0]=="Ref" and v[1]==int(r["Cell_mOhm"])]
 assert abs(max(v[-1] for v in lot[::2])*1000-float(r["Max_fixe_mV"]))<1e-5
 assert abs(max(v[-2] for v in lot)-float(r["SYS_avant_V"]))<1e-7
for r in m.read('../236-marge-io/Chutes.csv'):
 v,=[t for t in points if t[1]==r['Fab'] and t[2]==140 and str(t[3])==r['TX'] and t[4:9]==['24','24','0.5','30','ACK']]
 assert abs(v[9]-float(r['SYS_V']))<1e-7
 assert abs(v[11]-2.705-float(r['Garde_DC_mV'])/1000)<1e-7
