"""Recherche statique de la frontière SYS pour les 144 charges H174 sur H164."""
from pathlib import Path
import math,sys,os,csv
root=Path.cwd()
os.chdir('../174-horloge')
sys.path.insert(0,str(Path.cwd()))
import modele174 as m
def run(row,cell):
 x,p,act,cl,tx,bus=list(row.values())[:6]
 a,b,pull,rr=m.courants(float(x),float(p),float(act),float(cl),bus)
 args=a,b,pull,rr,bus=='ACK',int(tx)
 def calc(v):return m.point(*args,voc=v,cell=cell)
 u,w=calc(3.7),calc(4.1)
 if cell==.14:
  assert max(abs(t-float(row[k])) for t,k in zip(u,list(row)[12:24]))<6e-9
 # Les pertes résistives dépendent linéairement de I_buck à charge caméra fixée.
 # Identification de la partie constante et de la pente à deux points admissibles.
 q=u[1];off=u[0]-q;power=q*u[4]
 assert abs(w[1]*w[4]-power)<2e-10 and abs(w[0]-w[1]-off)<1e-10
 def droite(du,dw):
  r=(du-dw)/(q-w[1])
  return du-r*q,r
 a0,r0=droite(3.7-u[3],4.1-w[3])
 a1,r1=droite(u[3]-u[4],w[3]-w[4])
 assert r0>cell+.20 and r1>0
 def courant(v,r):
  d=v*v-4*r*power
  assert d>0
  return 2*power/(v+math.sqrt(d))
 target=3.2
 ib=courant(target-a1,r1)
 voc=target+a0+r0*ib
 check=calc(voc+1e-6)
 assert 0<check[3]-target<2e-6 and abs(check[1]-ib)<1e-6
 # Source 3,32 V. Extrapolation sous le seuil à charge forcée, sans créditer les sorties.
 low=courant(3.32-a0-a1,r0+r1)
 syslow=3.32-a0-r0*low
 assert (syslow>=target)==(3.32>=voc)
 ok332=None
 if syslow>target:
  actual=calc(3.32)
  assert abs(actual[3]-syslow)<1e-8
  ok332=int(min(actual[6]-.04*actual[13]-2.705,actual[8]-.04*m.kf*.035-2.605,actual[10]-.02*m.kf*(.16+.0128+(pull["R25"] if bus=="ACK" else 0))-1.43,actual[11]-3,actual[7]-2.705)>=0)
 # Boucle symétrique de 40 mΩ à 25 °C sur chaque alimentation. Retours séparés.
 io=check[6]-.04*check[13]
 av=check[8]-.04*m.kf*.035
 dv=check[10]-.02*m.kf*(.16+.0128+(pull['R25'] if bus=='ACK' else 0))
 return [x,p,act,cl,int(tx),bus,round(1000*cell),voc,ib+off,syslow,low+off,check[3],check[5],io,av,dv,check[11],1000*(io-2.705),ok332,int(syslow>=target),int(min(io-2.705,av-2.605,dv-1.43,check[11]-3,check[7]-2.705)>=0)]
rows=[run(r,c) for c in (.14,.40) for r in m.read('Grille.csv')]
assert len(rows)==288
os.chdir(root)
m.emit('Limites','XCLK PCLK Activite Charge_pF TX Bus Cell_mOhm Voc_SYS320_V Ibat_lim_A SYS332_V Ibat332_A SYS_verif_V ALDOIN_V IO_V AV_V DV_V ESP_V Garde_IO_mV Rails332_OK SYS332_OK Rails_lim_OK',rows)
stats=[]
for c in [140,400]:
 for tx in [0,1]:
  t=[r for r in rows if r[4]==tx and r[6]==c]
  assert len(t)==72
  stats.append([c,tx,min(r[7] for r in t),max(r[7] for r in t),min(r[9] for r in t),max(r[9] for r in t),max(r[8] for r in t),min(r[17] for r in t),sum(r[-2] for r in t),sum(r[-1] for r in t),sum(r[-3] or 0 for r in t)])
m.emit('Bilan','Cell_mOhm TX Voc_min_V Voc_max_V SYS332_min_V SYS332_max_V Ibat_lim_max_A Garde_IO_min_mV SYS332_OK Rails_lim_OK Conformes332',stats)
for r in stats:print(r)
