"""Croisement du premier acquittement complet, avant la fin du calcul LTspice."""
import marge as x
import hashlib,csv,sys
from pathlib import Path
fab=sys.argv[1]
assert fab in ('J','P')
src='Capture'+fab
data=x.m.read(Path(src+'-partiel.csv'))
assert all(r['SHA256_cir']==hashlib.sha256(Path(src+'.cir').read_bytes()).hexdigest() for r in data)
row,=[r for r in data if r['Phase']=='bref' and r['Plus']=='ji' and r['Moins']=='ret']
x.fab=fab
x.configuration(fab,0)
lt=float(row['Min_V'])
out=[]
for d in (12,24):
 rc=x.simulation(175,20,d,complet=True,scale=1)[1]
 out.append([fab,d,lt,rc,(lt-rc)*1e6])
 print(out[-1])
assert abs(out[-1][-1])<5 and abs(out[-1][-1]-out[0][-1])<1
x.m.emit(src+'-bref','Fab Div LT_V RC_V Ecart_uV',out)
