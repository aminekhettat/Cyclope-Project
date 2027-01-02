"""Rejeu LTspice de 1,5 µs avec les courants de H282 et l'état initial calculé."""
from modele import *
ts,I,U,it,J,vc=solve(10,'J','fin','coeur','complet',True)
R,X,_=network('J','fin','coeur')
start=int(np.searchsorted(ts,57500));end=start+151
def pwl(y):
 return 'PWL('+' '.join(f'{j*10}n {v:.14g}' for j,v in enumerate(y[start:end]))+')'
lines=['* H283 V33 double port 607.505 to 609.005 us',
 '.options plotwinsize=0 reltol=1e-6 numdgt=12 method=trap',
 'Ibus bus 0 '+pwl(J[:,0]),'Irf rf 0 '+pwl(J[:,1]),'Iaux aux 0 '+pwl(J[:,2]),'Vaux aux 0 0']
for j in range(9):
 a='bus' if j==8 else f'c{j}';z='bus' if j<4 else 'rf'
 if j<8:lines.append(f'C{j} {a} 0 {C[j]}n Rser=0 IC={vc[start,j]}')
 lines.append(f'Vx{j} {a} b{j} 0')
 lines.append(f'L{j} b{j} r{j} {L[j,j]}n Rser={R[j,j]} Rpar=1T IC={I[start,j]}')
 last=f'r{j}'
 for h in range(9):
  if h==j:continue
  name=f'u{j}x{h}'
  lines.append(f'H{j}x{h} {last} {name} Vx{h} {R[j,h]}')
  last=name
  if h<j:lines.append(f'K{j}x{h} L{j} L{h} {L[j,h]/np.sqrt(L[j,j]*L[h,h])}')
 lines.append(f'Ve{j} {last} {z} '+pwl(J[:,2:]@X[j]))
lines.append('Bvia via 0 V=I(Vx8)-I(Vx2)-I(Vx3)-I(Vaux)')
expect=[]
for q in (10,25,40,55,70,85,100,115,130):
 for signal,y in [('via',it),('lien',I[:,8]),('c10',I[:,2]),('c11',I[:,3])]:
  exp={'via':'V(via)','lien':'I(Vx8)','c10':'I(Vx2)','c11':'I(Vx3)'}[signal]
  lines.append(f'.meas tran m{q}_{signal} FIND {exp} AT={q*10}n')
  expect.append([q,signal,ts[start+q]*.001+550,y[start+q]])
p=home/'Boucle.cir';body='\n'.join(lines+['.tran 0 1500n 0 200p uic','.end',''])
if p.exists():assert p.read_text()==body
else:p.write_text(body)
save(str(home/'Attendus'),'Index Nom Temps_us Courant_A',expect)
