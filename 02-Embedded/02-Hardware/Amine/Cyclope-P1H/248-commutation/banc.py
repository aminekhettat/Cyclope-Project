"""Banc à commutation H07 avec réseau passif H245 et H246."""
import math,csv
from pathlib import Path
import numpy as np
def read(p):
 with open(p+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def reseau(lines,L,refs,noeuds,caps,rlink):
 n=len(refs)
 M=L+np.diag([.5 if k!='U3U4' else 0 for k in refs])
 assert np.linalg.eigvalsh(M).min()>0 and np.allclose(M,M.T)
 for i,k in enumerate(refs):
  if k=='U3U4':lines.append(f'L{k} out radio {M[i,i]:.12g}n Rser={rlink:.12g}')
  else:
   lines.append(f'{k} x{k} 0 {caps[i]/2:g}n Rser=20m')
   lines.append(f'L{k} x{k} {noeuds[i]} {M[i,i]:.12g}n Rser=0')
  for j in range(i):
   coef=M[i,j]/math.sqrt(M[i,i]*M[j,j])
   assert abs(coef)<1
   lines.append(f'K{k}_{refs[j]} L{k} L{refs[j]} {coef:.12g}')
for nom in ('H227','V1','V2','C22'):
 root='../233-boucles' if nom=='H227' else '../245-cem/test-reports/V1'
 carte='H227' if nom=='H227' else 'V1'
 r=next(float(r['Cuivre_ohm']) for r in read('../245-cem/Source') if r['Carte']==carte and r['Fab']=='J')
 rl=next(float(r['Rliaison_ohm']) for r in read('../246-v33/Resultats') if r['Carte']==carte and r['Fab']=='J')
 lines=[f'* H248 {nom} - SYS 3.32 V, copper J 70 C, Ceff 50 percent',
 '.include TPS63802_TRANS.LIB','Vsys src 0 3.32',f'Lsrc src vin 20n Rser={r+.09:.12g}',
 'Ven en 0 PWL(0 0 5u 0 5.2u 3)','Xreg 0 en fb 0 sw1 sw2 0 pg vin out TPS63802_TRANS',
 'L1 sw1 sw2 470n Rser=44.936598m','R9 out fb 280k','R10 fb 0 49.9k','R11 out pg 100k']
 keys=['C7','C5','C6'];L=np.zeros((3,3))
 for row in read(root+'/Mutuelles'):
  if row['Boucle']=='Entree':
   i,j=[keys.index(row[x]) for x in ('A','B')];L[i,j]=L[j,i]=float(row['M_nH'])
 reseau(lines,L,keys,['vin']*3,[1000 if nom=='V2' else 100,10000,10000],rl)
 rows=read('../246-v33/Inductances'+carte);keys=[row['Ref'] for row in rows]
 assert keys=='C8 C9 C10 C11 C12 C22 C21 C113 U3U4'.split()
 L=np.array([[float(row[k]) for k in keys] for row in rows])
 reseau(lines,L,keys,['out']*4+['radio']*4,[1000 if nom=='V2' else 100,22000,22000,22000,100,1000 if nom in ('C22','V2') else 100,10000,100],rl)
 lines.extend("""Vrf rf 0 PWL(0 0 550u 0 555u .095 600u .095 600.1u .355 700.1u .355 700.2u .095 800u .095)
Vaux aux 0 PWL(0 0 550u 0 555u .100 600u .100 600.1u .120 700.1u .120 700.2u .100 800u .100)
Bradio radio 0 I=V(rf)*limit(V(radio)/2.8,0,1)
Baux out 0 I=V(aux)*limit(V(out)/2.8,0,1)
.options method=trap reltol=.002 trtol=7
.tran 0 800u 0 25n
.save V(vin) V(out) V(radio) V(pg) I(L1) I(Vsys) V(rf) V(aux)
.meas tran pgon WHEN V(pg)=2 RISE=1
.meas tran dem MAX V(out) TO 550u
.meas tran creux MIN V(radio) FROM 600u TO 700.1u
.meas tran local MIN V(out) FROM 600u TO 700.1u
.meas tran vinbas MIN V(vin) FROM 600u TO 700.1u
.meas tran bobine MAX I(L1)
.meas tran haut MAX V(radio) FROM 700.1u TO 800u
.meas tran mini MIN V(radio) FROM 780u TO 800u
.meas tran maxi MAX V(radio) FROM 780u TO 800u
.meas tran perte AVG (V(out)-V(radio)) FROM 650u TO 700u
.meas tran entree AVG (-V(src)*I(Vsys)) FROM 650u TO 700u
.meas tran sortie AVG (V(radio)*V(rf)+V(out)*V(aux)) FROM 650u TO 700u
.end""".replace('.save V(vin)', '.save V(src) V(vin)').splitlines())
 Path('U3'+nom+'.cir').write_text('\n'.join(lines)+'\n')
