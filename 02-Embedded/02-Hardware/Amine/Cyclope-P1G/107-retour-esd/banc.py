"""Injecter les trajets de cuivre extraits dans une étude de sensibilité."""
from pathlib import Path
import csv
rows=[x for x in csv.DictReader(open('surface.csv'),delimiter=';') if float(x['maille_mm'])==.01]
assert [r['lot'] for r in rows]==['90','107']
def choix(k):return 'if(rev==107,'+rows[1][k]+','+rows[0][k]+')'
s=Path('../58-esd/esd58.cir').read_text()
s='P1G107 USB DM local return, synthetic pulse\n.step param rev list 90 107\n'+s[s.index('.step param lmm'):s.index('* 55')]
s+='.param stub=0 gnd='+choix('trajet_mm')+' rcu='+choix('R_mOhm')+'\n'
src=Path('../58-esd/esd58.cir').read_text()
s+=src[src.index('I1 0 tap'):]
s=s.replace('Lg ret 0 {loop58+gnd*lmm} Rser=1m','Lg ret fut {gnd*lmm} Rser={rcu*1m}\nLf fut 0 {loop58} Rser=1m')
Path('retour107.cir').write_text(s)
s=s.replace('.step param lmm list .3n .7n','.param lmm=.7n').replace('.step param imax list 1 5','.param imax=5').replace('.step param tr list .8n 2n','.param tr=.8n')
s=s.replace('.tran 0 12n 0 2p','''* Proxy capacitive coupling to charge enable, no input clamping
.step param parasite list 20f 100f 300f 1p
.step param charge list 0 1
.step param cin list 3p 15p
Vsys sys 0 3.2
R101 sys ce 10k
R125 sys ce 5.1k
Rmos ce 0 {if(charge,10,1G)}
Cce ce 0 {cin}
Cx fut ce {parasite}
.tran 0 24n 0 2p''').replace('V(tap) V(ret)','V(tap) V(ret) V(fut) V(ce)').replace('.end','''.meas tran mini MIN V(ce)
.meas tran maxi MAX V(ce)
.meas tran dernier FIND V(ce) AT 23n
.end''')
Path('commande107.cir').write_text(s)
