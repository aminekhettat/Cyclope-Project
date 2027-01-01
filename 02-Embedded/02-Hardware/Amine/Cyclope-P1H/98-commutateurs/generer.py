"""Tester les régimes avant déclenchement du blocage inverse. Pas de modèle interne du seuil."""
from pathlib import Path
import itertools,csv
def cases():
 for j,(r,c,load,fall,stop) in enumerate(itertools.product([.15,.175],[1,2.2],[.0128,.035],[5,50,500],['actif','avant','apres'])):
  yield dict(n=j,R=r,C_uF=c,I_A=load,rampe_us=fall,coupure=stop)
def build():
 lines=['* H98 Reverse conduction with active switches vs effective channel opening',
        '.model gate SW(Ron=1m Roff=1T Vt=0.5 Vh=0)',
        '.options reltol=.0001']
 for t in (5,50,500):
  lines.append(f'Vsrc{t} src{t} 0 PWL(0 2.8 10u 2.8 {10+t}u 1.2)')
 lines+=['Vactif actif 0 1','Vavant avant 0 PWL(0 1 8.999u 1 9u 0)',
         'Vapres apres 0 PWL(0 1 10.999u 1 11u 0)']
 for x in cases():
  j=x['n'];f=x['rampe_us'];cmd=x['coupure']
  lines += [f'R{j} src{f} i{j} {x["R"]-.001:.6f}',
            f'S{j} i{j} o{j} {cmd} 0 gate',
            f'Rload{j} o{j} 0 {2.8/x["I_A"]:.9f}',
            f'C{j} o{j} 0 {x["C_uF"]}u',
            f'Sq{j} o{j} q{j} 0 {cmd} qod',
            f'Rq{j} q{j} 0 149.999',
            f'.save I(R{j}) V(o{j})',
            f'.meas tran pic{j} MAX (-I(R{j})) FROM=10u TO=515u',
            f'.meas tran charge{j} INTEG max(-I(R{j}),0) FROM=10u TO=515u',
            f'.meas tran fin{j} FIND V(o{j}) AT=515u']
 lines+=['.model qod SW(Ron=1m Roff=1T Vt=-0.5 Vh=0)','.tran 0 516u 0 100n','.end']
 Path('inverseH98.cir').write_text('\n'.join(lines)+'\n')
if __name__=='__main__':build()
