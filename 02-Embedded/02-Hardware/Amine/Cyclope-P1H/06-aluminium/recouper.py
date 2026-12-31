from modele import *
import sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def calc():
 references=[]
 for a in arch:
  for n in ('nu','plan'):
   for port in (False,True):
    g,c,b=network(a,n,8,port)
    # Paliers constants représentatifs, sans coupure
    p=np.array([.21,.39,.002,.012]) if port else charge(a,.4,.32,3.3,.8)
    expected=thermal(a,n,8,port,7200,p[None,:,None],35)[:,0]
    references.append((a,n,port,g,c,b,p,expected))
 return references
def deck(ref):
 lines=['* Analogie 1V/K, 1A/W, 1F/(J/K), temperature absolue en degres Celsius','.step param idx 0 11 1','Va amb 0 35','Vb corps 0 34']
 def tab(v):return '{table(idx,'+','.join(f'{j},{value:.12g}' for j,value in enumerate(v)) + ')}'
 for i in range(8):
  lines.append(f'C{i} n{i} 0 '+tab([x[4][i] for x in ref])+' ic=35')
  for j in range(i):
   q=[-x[3][i,j] for x in ref]
   if max(q):lines.append(f'R{i}{j} n{i} n{j} '+tab([1/max(z,1e-12) for z in q]))
  for j,node in enumerate(('amb','corps')):
   q=[x[5][i,j] for x in ref]
   if max(q):lines.append(f'R{i}{node} n{i} {node} '+tab([1/max(z,1e-12) for z in q]))
  lines.append(f'.meas tran t{i} find V(n{i}) at=7200')
 for j,i in enumerate((0,1,2,6)):
  lines.append(f'I{i} 0 n{i} '+tab([x[6][j] for x in ref]))
 Path('aluH06.cir').write_text('\n'.join(lines+['.tran 0 7200 0 1 uic','.end','']))
ref=calc()
if len(sys.argv)==1:deck(ref)
else:
 out=lire('aluH06',12)
 for x in out:
  a,n,port,*_,v=ref[int(x['idx'])]
  x.update(arch=a,plaque=n,porte=int(port),erreur_max=max(abs(x['t'+str(i)]-v[i]) for i in range(8)))
 export('recoupement',out)
 print('Écart maximal des 96 températures finales en K',max(x['erreur_max'] for x in out))
 assert max(x['erreur_max'] for x in out)<.002
