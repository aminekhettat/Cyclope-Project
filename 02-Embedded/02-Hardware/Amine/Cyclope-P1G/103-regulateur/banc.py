"""Séparer la charge du câble de la sortie régulée de U5."""
from pathlib import Path
for nom,src in (('commun','102-milieu/milieu102'),('separe','99-redondance/double99')):
 s=Path('../'+src+'.cir').read_text()
 s='P1G103 '+nom+' regulated button\n'+s.split('\n',1)[1]
 s=s.replace('.05 100 1G','100 1G').replace('.step param panne list 0 1 2 3 4 5 6 7 8','.step param panne list 0 1 5\n.step param soft list 250u 550u 1m\n.step param cap list .55 1.10')
 s=s.replace('icc=if(coin,.9,.03)','icc=.9')
 s=s.replace('Cverrou local 0 {ctot}\nRrepos local 0 3300\nRbp local 0 {rcle}','''* TLV75528P proxy, supply and enable connected together
Centree local 0 {2.3u*cap} Rser=.02
Csortie aon 0 {2.8u*cap} Rser=.02
Suv ref valide local 0 uven
.model uven SW(Ron=1 Roff=1T Vt={if(coin,1.42,1.19)} Vh=.02)
Ruven valide 0 1k
Css ss 0 1n
Bss 0 ss I=if(V(valide)>.5 & V(ss)<2.8,2.8n/soft,0)
Binverse inverse 0 V=1-V(valide)
Sss ss 0 inverse 0 reset
Breg local aon I=limit((min(V(local)-.10,min(2.8,V(ss)))-V(aon))/.5,0,.5)
Raux local 0 33k
Rcharge aon 0 4700
Rpull aon pb 330
Cpb pb 0 {100n*cap}
Rserie pb cle 68
Rbp cle 0 {if(bouton,.2,1G)}''')
 s=s.replace('.save V(plus)', '.save V(aon) V(plus)').replace('.meas tran avant', '''.meas tran regule FIND V(aon) AT=23m
.meas tran residu FIND V(aon) AT=55m
.meas tran avant''')
 if 'tran diff' not in s:s=s.replace('.meas tran rapide','.meas tran diff MAX V(plus,moins) FROM 0 TO 23m\n.meas tran rapide')
 s=s.replace('V(ss)<2.8','V(ss)<3.1').replace('2.8n/soft,0)','2.8n/soft,0)')
 # Limiter la rampe interne par une diode idéale de simulation.
 s=s.replace(' & V(ss)<3.1','').replace('Css ss 0 1n','Css ss 0 1n\nBclamp ss 0 I=max(0,V(ss)-3.1)')
 Path(nom+'103.cir').write_text(s)
# Avec et sans décharge interne après UVLO
s=Path('commun103.cir').read_text().replace('100 1G','100').replace('.step param pont list 100','.param pont=100')
s=s.replace('.step param panne list 0 1 5','.param panne=0\n.step param decharge list 0 1')
s=s.replace('.step param soft list 250u 550u 1m','.param soft=550u').replace('Sss ss','Svidange aon 0 inverse 0 purge\n.model purge SW(Ron={if(decharge,120,1G)} Roff=1T Vt=.5)\nSss ss')
s=s.replace('.meas tran regule','.meas tran fin_aon TRIG V(q) VAL=.5 RISE=1 TARG V(aon) VAL=.4 FALL=1\n.meas tran regule')
s=s.replace('.tran 0 56m','.tran 0 70m')
Path('purge103.cir').write_text(s)
