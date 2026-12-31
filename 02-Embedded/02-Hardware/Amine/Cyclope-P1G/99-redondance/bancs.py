"""Injecter séparément l'ouverture ou le court-circuit de chaque MLCC."""
from pathlib import Path
src=Path('../98-filtrage/verrou98.cir').read_text()
for nom,n,cap in [('serie',2,'22u'),('double',4,'10u')]:
 lines=[]
 for i in range(n):
  a,b=[('plus','a'),('a','moins'),('plus','b'),('b','moins')][i]
  lines += [f'C{i+4} {a} {b} {{if(panne=={i+1},20p,{cap}*kcap)}} Rser=.02',f'Rf{i+4} {a} {b} {{if(panne=={i+5},.05,1G)}}']
 s=src.replace('P1G98','P1G99 '+nom).replace('.05 10 47 100 150 1000 1G','.05 100 1G').replace('.step param pente list 1u 100u 300u','.param pente=150u kcap=if(coin,1.10,.7)\n.step param panne list 0 '+' '.join(str(j+i) for j in [1,5] for i in range(n)))
 s=s.replace('C4 plus moins {if(coin,11u,7u)}','\n'.join(lines)).replace(' & V(ramp)<5','').replace('plotwinsize=0','trtol=7').replace('0 2u','0 4u')
 s=s.replace('.meas tran usb','.meas tran tard FIND V(q) AT=29.99m\n.meas tran usb')
 Path(nom+'99.cir').write_text(s)
