"""Synthèse nodale des matrices de ports. Aucun changement de la carte."""
from modele174 import *
import numpy as np
def circuit(net,root,nodes,rev):
 z=matrix(net,rev,True)
 m=1.1965*np.array([[z[i][j] for j in nodes] for i in nodes])
 if net=='GND':
  t=np.eye(len(nodes));keys=list(nodes)
  t[keys.index('pack'),keys.index('pack')]=-1
  for s in ('radio',):t[keys.index(s),keys.index('buck')]=1
  m=t@m@t.T
 assert np.linalg.eigvalsh(m).min()>1e-8
 Y=np.linalg.inv((m+m.T)/2)
 assert np.max(abs(m@Y-np.eye(len(nodes))))<1e-5
 lines=[]
 for i,p in enumerate(nodes.values()):
  for j,q in enumerate(nodes.values()):
   if i==j:
    lines.append(f'R{net}_{i} {p} {root} {1/Y[i,i]:.12g}')
    continue
   lines.append(f'G{net}_{i}_{j} {p} {root} {q} {root} {Y[i,j]:.12g}')
 return lines
a,b,pull,r95=courants(20,10,.5,15,'ACK')
repos=point(a,b,{'R39':pull['R39']},r95,False,1)
actif=point(a,b,pull,r95,True,1)
for name,step,mode,cap in [('Fixe',2,0,1),('Bus',2,1,1),('Fin',.5,1,1),('Reduit',2,1,.5)]:
 lines=['H174 capture, IO differentiel, charge SCCB '+name]
 lines+=circuit('GND','0',dict(pack='gp',buck='gb',radio='gr',analogique='ga',io='gi',**{u:'g'+u for u in logic},R95='g95'),157)
 lines+=circuit('DOVDD','io',dict(io='jo',**{u:'o'+u for u in logic},R24='clk',R25='dat',R39='pd'),157)
 lines+=['Vldo amont 0 2.716',f'Rserie amont io {new["AL1","io"]*k+.175}',
  f'Rflex jo ji {.02*kf}',f'Rret ret gi {.02*kf}',
  'Icap ji ret .0128','Iav 0 ga .035','Idv gb ret .080','Iesp gb gr .355',
  'Vordre ctl 0 PWL(0 0 5u 0 5.005u 1 6.25u 1 6.255u 0 12u 0 12.005u 1 17u 1 17.005u 0 23u 0 23.005u 1)',
  f'Bpack gp 0 I={repos[0]}+V(ctl)*({actif[0]-repos[0]})',
  f'Bbuck 0 gb I={repos[1]}+V(ctl)*({actif[1]-repos[1]})',
  f'C152 io 0 {cap}u Rser=20m',f'C19 jo gi {cap*100}n Rser=20m']
 for u in logic:
  lines.append(f'C{u} o{u} g{u} {cap*100}n Rser=20m')
  if u in b:lines.append(f'Ib{u} gb g{u} {b[u]}')
  if a[u]:lines.append(f'Ia{u} o{u} g{u} {a[u]-(r95 if u=="U161" else 0)}')
 lines+=[f'I95 oU161 g95 {r95}']
 if not mode:
  lines.extend([f'Ip pd gr {pull["R39"]}',f'Bc clk gr I=V(ctl)*{pull["R24"]}',f'Bd dat ret I=V(ctl)*{pull["R25"]}'])
 else:
  lines+=['R39 pd gr 1485','R24 clk scl 1485','R25 dat sda 1485','Cs scl gr 47p','Cd sda ret 47p',
          'Sc scl gr ctl 0 drain','Sd sda ret ctl 0 drain','.model drain SW(Ron=15 Roff=1G Vt=.5 Vh=0)']
 lines+=[f'.tran 0 35u 0 {step}n','.options method=gear reltol=.00001 vntol=1n numdgt=10 plotwinsize=0']
 for label,request in [('repos','FIND @ AT=4u'),('bref','MIN @ FROM 5u TO 7u'),('long','MIN @ FROM 12u TO 18u'),('plateau','FIND @ AT=34.9u'),('bas','MIN @ FROM 0 TO 35u')]:
  lines.append(f'.meas tran io_{label} '+request.replace('@','V(ji,ret)'))
 for u in logic:lines.append(f'.meas tran io_{u} MIN V(o{u},g{u}) FROM 0 TO 35u')
 Path(name+'.cir').write_text('\n'.join(lines+['.end','']))
