"""Synthèse nodale des matrices de ports. Aucun changement de la carte."""
from modele import *
from charges import *
import numpy as np
def circuit(net,root,nodes,rev):
 z=matrix(net,rev,True)
 m=1.1965*np.array([[z[i][j] for j in nodes] for i in nodes])
 if net=='GND':
  t=np.eye(len(nodes));keys=list(nodes)
  t[keys.index('pack'),keys.index('pack')]=-1
  for s in ('radio','ldo'):t[keys.index(s),keys.index('buck')]=1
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
for rev in (157,):
 path=Path('../157-camera')/('elargi.cir' if rev==157 else 'banc.cir')
 lines=[f'H164 carte Renfort 70C, masse partagee, coeur TLV75515P','.param nominal=0 court=1 panne=0']
 for l in path.read_text().splitlines()[1:]:
  if l.startswith("Ral1 "):l="Ral1 supply al1 {k*%.9f}"%new["AL1","io"]
  if l.startswith(('Rio ','Rav ','Rret ','R33 ','Rd ','Baux ','Bja ','Rsonde ','.meas ','.save ','.end')):continue
  if l.startswith('V33 '):l=l.replace('src 0','src gb')
  if l.startswith('X4 '):l=l.replace('en 0','en gl')
  if l.startswith('Ven '):l=l.replace('en 0','en gb')
  if l.startswith('C155 '):l=l.replace('local 0','local gl')
  if l.startswith('C156 '):l=l.replace('ldo 0','ldo gl')
  if l.startswith(('R26 ','R37 ')):l=l.replace(' 0 ',' gr ')
  lines.append(l)
 lines+=circuit('GND','0',dict(pack='gp',buck='gb',radio='gr',analogique='ga',io='gi',ldo='gl',**{u:'g'+u for u in logic}),rev)
 lines+=circuit('DOVDD','io',dict(io='jo',**{u:'o'+u for u in logic}),rev)
 lines+=circuit('V33','src',dict(radio='esp',coeur='an',**{u:'p'+u for u in logic[:3]}),rev)
 res=lambda n,t:new[n,t] if rev==157 else R[n,t]
 # Courant de retour du convertisseur et débit du pack prescrits au plateau.
 ib=sim(rev,'Fiche',0,3.32,.14,70,.094144,0)[0]
 buck=ib-.006-.018-.028-.000121
 lines.extend([f'Rav av ja {{{res("AVDD","analogique"):.9f}*k+flex}}',
               f'Rd ldo jd {{{res("DVDD","coeur"):.9f}*k+flex/2}}',
               'Rio jo ji {flex/2}','Rret ret gi {flex/2}','Rsonde ja ga 10Meg',
               'Bja ja ga I=(20u+.02798*V(test))*limit(V(ja,ga)/2.5,0,1)',
               'Besp esp gr I=.095*limit(V(esp,gr)/3,0,1)',
               f'Bpack gp 0 I={ib:.10f}*V(test)',f'Breg 0 gb I={buck:.10f}*V(test)'])
 for u in logic:
  lines.append(f'B{u} o{u} g{u} I={.3 if u in logic[:3] else .05}*(.0025+.0155*V(test))*limit(V(o{u},g{u})/2.5,0,1)')
  if u in logic[:3]:lines.append(f'Bp{u} p{u} g{u} I=.006666667*V(test)')
 for name,node in [('module','ji,ret'),('analog','ja,ga'),('core','jd,ret'),('radio','esp,gr'),('masse','gi'),('ecart','gi,gl')]+[(u,'o'+u+',g'+u) for u in logic]:
  lines.append(f'.meas tran {name} FIND V({node}) AT=14.5m')
  lines.append(f'.meas tran bas_{name} MIN V({node}) FROM 14m TO 15m')
 lines+=['.end']
 Path(f'R164.cir').write_text('\n'.join(lines)+'\n')
