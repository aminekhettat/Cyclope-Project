"""Sensibilité aux mutualités de boucle, modèle réduit à un élément série par voie."""
import csv,sys,itertools
sys.path.insert(0,'../103-extremes-video')
from balayage import names,routes,np,save
from pathlib import Path
pins={q['plan'].lower():int(q['contact']) for q in csv.DictReader(open('j2.csv'),delimiter=';')}
pos=np.array([pins[n] for n in names])*.5
def part(d,length):
 # Intégrale de Neumann de deux filaments rectilignes de longueur identique, mm -> nH.
 return .2*(length*np.arcsinh(length/d)-np.hypot(length,d)+d)
def matrix(mode,length=21,radius=.05,height=.1,extra=1):
 dist=abs(pos[:,None]-pos)
 selfpart=part(np.maximum(dist,radius),length)
 if mode=='fil':
  ret=part(abs(pos-7.5),length)
  m=selfpart-ret[:,None]-ret+part(radius,length)
 elif mode=='plan':
  m=selfpart-part(np.hypot(dist,2*height),length)
 elif mode=='temoin':
  m=np.eye(11)*55*length*.006
 else:raise ValueError(mode)
 # Même piste PCB que H103, L=Z0*TD. Le paramètre extra regroupe contact et transition.
 m=m+np.diag([55*.006*routes[n] for n in names])+extra
 assert np.linalg.eigvalsh(m)[0]>0
 return m
cap=np.array([7.5+(.126+.006*routes[n])*1000/55 for n in names])
def pattern(mode):
 return np.array([-1 if n=='pclk' or (mode=='vsync' and n=='vsync') else 1 for n in names])
def cases():
 return itertools.product(('fil','plan','temoin'),('tous','vsync'),(35,65))
if __name__=='__main__':
 lines=['* H116 11 voies, premier front PCLK, boucle de nappe et PCB reduits','.options plotwinsize=0 reltol=.0001']
 rows=[]
 for j,(mode,state,r) in enumerate(cases()):
  m=matrix(mode)
  for i,(name,d) in enumerate(zip(names,pattern(state))):
   tag=f'{j}x{i}'
   drive='.14 2.66' if d>0 else '2.66 .14'
   lines.extend([f'V{tag} a{tag} 0 PULSE({drive} 8n 4n 4n 46n 100n)',f'R{tag} a{tag} b{tag} {r}',f'L{tag} b{tag} v{tag} {m[i,i]:.10f}n',f'C{tag} v{tag} 0 {cap[i]:.10f}p',f'.save V(v{tag})'])
   for k in range(i):
    coupling=m[i,k]/np.sqrt(m[i,i]*m[k,k])
    lines.append(f'K{tag}x{k} L{tag} L{j}x{k} {coupling:.12f}')
   if j%4==0:rows.append(dict(mode=mode,voie=name,**dict(zip(names,m[i]))))
  lines.append(f'.meas tran mini{j} MIN V(v{j}x{names.index("pclk")})')
 Path('nappeH116.cir').write_text('\n'.join(lines+['.tran 0 40n 0 5p','.end'])+'\n')
 save('matrices',rows)
