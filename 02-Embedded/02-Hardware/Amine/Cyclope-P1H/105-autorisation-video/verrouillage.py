"""Limites d'autorité de GPIO12 et du transistor KILL. Essais de défaut purement virtuels."""
from pathlib import Path
import itertools
def cases():
 for j,(fail,kill,ri) in enumerate(itertools.product(('actif','ouvert','bloque_bas','court_100'),(0,1),(10000,100000))):
  yield dict(j=j,defaut=fail,kill=kill,ri=ri)
def build():
 s=['* H105 reset inhibition and contention test, no physical short','Vio v 0 2.884',
    'Vsw s 0 PWL(0 0 1u 0 1.001u 1)','Vkill k 0 PWL(0 0 2u 0 2.001u 1)',
    '.model clamp SW(Ron=5 Roff=1T Vt=.5)','.model gpio SW(Ron=65 Roff=1T Vt=.5)']
 for x in cases():
  j=x['j'];n=f'z{j}';f=x['defaut']
  s+=[f'R{j} v {n} 1485',f'Ri{j} v {n} {x["ri"]}',f'C{j} {n} 0 160.5p',f'Roe{j} {n} 0 1.666667Meg']
  if f in ('actif','court_100'):s.append(f'S{j} {n} 0 s 0 gpio')
  if f=='bloque_bas':s.append(f'Rd{j} {n} 0 65')
  if f=='court_100':s.append(f'Rf{j} v {n} 100')
  if x['kill']:s.append(f'Sk{j} {n} 0 k 0 clamp')
  for tag,at in [('initial',.9),('logiciel',1.9),('materiel',2.9)]:s.append(f'.meas tran {tag}{j} FIND V({n}) AT={at}u')
 s+=['.tran 0 3u 0 1n','.end','']
 Path('arbitreH105.cir').write_text('\n'.join(s))
if __name__=='__main__':build()
