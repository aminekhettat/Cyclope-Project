"""Partage résistif, à courant de charge fixé comme en H232."""
import csv,re,math
from pathlib import Path
from itertools import product
import numpy as np
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def write(n,h,t):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split())
  for r in t:
   assert len(r)==len(h.split())
   w.writerow([round(float(x),9) if isinstance(x,(float,np.floating)) else x for x in r])
board=Path('../227-sda/Liaisons/Cyclope.kicad_pcb').read_text()
pads=re.findall(r'\(pad "([AB](?:1|4|9|12))" smd rect\s+\(at ([^)]*)\)\s+\(size ([^)]*)\)',board)
assert len(pads)==8
assert len(set((x,y) for _,x,y in pads))==4
names={'GND':('A1','A12','B1','B12'),'USB5':('A4','A9','B4','B9')}
pos={p:(x,y) for p,x,y in pads}
for a,b,c,d in names.values():assert pos[a]==pos[d] and pos[b]==pos[c] and pos[a]!=pos[b]
write('Empreinte','Net Paire X_local Y_local Angle W H',[[net,p+'+'+q,*pos[p][0].split(),*pos[p][1].split()] for net,(a,b,c,d) in names.items() for p,q in [(a,d),(b,c)]])
options={'egaux':(50,50),'haut1':(150,50),'haut2':(50,150),'ouvert1':(None,50),'ouvert2':(50,None)}
def prepare(fab,n):
 data=read(fab+'-'+n+('-0.14' if n=='GND' else '-0.04')+'-Ports')
 keys=[r['Port'] for r in data]
 assert keys[-4:]==['J1.'+s for s in names[n]]
 M=np.array([[float(r[p]) for p in keys] for r in data])*1.1965
 assert max(abs(M[-4]-M[-1]))<1e-6 and max(abs(M[-3]-M[-2]))<1e-6
 return keys,M
def solve(pair,load,mode):
 keys,M=pair
 R=options[mode];u=load['prise']
 i=np.array([load.get(p,0.) if p!='prise' else 0. for p in keys])
 offset=(M@i)[-4:-2]
 z=M[-4:-2,-4:-2]
 if R[0] is None:branch=np.array([0.,u])
 elif R[1] is None:branch=np.array([u,0.])
 else:
  T=z+np.diag(R)
  branch=np.linalg.solve(np.array([T[0]-T[1],[1,1]]),[offset[1]-offset[0],u])
 assert min(branch)>-1e-8 and abs(sum(branch)-u)<1e-9
 i[-4:-2]=branch
 v=M@i
 assert max(abs(v[-4:-2]-offset-z@branch))<1e-6
 common=[v[j-4]+R[j]*branch[j] for j in range(2) if R[j]!=None]
 assert max(common)-min(common)<1e-6
 loss=sum((r or 0)*a*a for r,a in zip(R,branch))
 assert abs(common[0]*u-branch@v[-4:-2]-loss)<1e-6
 return branch,common[0],loss,i@v,i
rows=[];terms=[]
for fab in ('J','P'):
 g=prepare(fab,'GND');b=prepare(fab,'USB5')
 tubes=read(fab+'-GND-0.14-Tubes')
 T=np.array([float(r['I_par_A']) for r in tubes]).reshape(len(g[0]),-1)
 source=read('../232-courant/Detail-'+fab)
 for profile,port in product(['Charge_active','Charge_seule'],['0.5','1.0']):
  phases={}
  for r in source:
   if r['Coin']=='Chaud' and r['Profil']==profile and r['USB_A']==port:
    d,load=phases.setdefault(int(r['Phase']),(float(r['ms']),{}))
    load.setdefault(r['Net'],{})[r['Port']]=float(r['A'])
  assert sum(d for d,_ in phases.values())==200
  for mb,mg in product(options,repeat=2):
   power=[];amps=[];volt=[];curr=[];supply=[]
   for phase,(d,load) in phases.items():
    u=load['USB5']['prise']
    a,v1,p1,c1,_=solve(b,load['USB5'],mb)
    z,v2,p2,c2,ivec=solve(g,load['GND'],mg)
    drop=v1+v2+u*(190+60.815691266)
    volt.append(5-drop/1000)
    curr.append(ivec@T)
    power.append([d/200,p1+p2,c1,c2])
    amps.append([*a,*z]);supply.append(u)
    terms.append([fab,profile,port,mb,mg,phase,d,u,*a,*z,v1,v2,volt[-1]])
   w,q,x,y=np.array(power).T
   rms=np.sqrt(w@(np.array(amps)**2))
   ir=np.sqrt(w@(np.array(curr)**2))
   j=int(ir.argmax())
   rows.append([fab,profile,port,mb,mg,math.sqrt(w@np.square(supply)),*rms,*np.max(amps,axis=0),w@q,w@x,w@y,min(volt),ir[j],tubes[j]['X_mm'],tubes[j]['Y_mm'],tubes[j]['Etage']])
   if profile=='Charge_active' and port=='1.0' and (mb,mg) in [('egaux','egaux'),('ouvert2','ouvert2')]:print(np.round(rows[-1][5:19],5))
write('Phases','Fab Profil Port_A Pos Neg Phase ms Total_A A4_B9_A A9_B4_A A1_B12_A A12_B1_A Pos_mV Neg_mV VBUS_V',terms)
write('Repartition','Fab Profil Port_A Pos Neg RMS_A A4_B9_eff A9_B4_eff A1_B12_eff A12_B1_eff A4_B9_pic A9_B4_pic A1_B12_pic A12_B1_pic Contacts_mW USB5_mW GND_mW VBUS_min_V Tube_max_eff_A X Y Etage',rows)
print('Minimum VBUS',min(r[17] for r in rows))
assert len(rows)==200 and len(terms)==500
