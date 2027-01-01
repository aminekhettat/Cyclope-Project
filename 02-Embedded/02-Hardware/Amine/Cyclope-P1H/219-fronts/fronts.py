from pathlib import Path
import sys,csv
sys.path.insert(0,'../184-fronts')
import rc
source=Path('FrontFin.cir')
lines=[s.split() for s in source.read_text().splitlines()[1:] if s and not s.startswith('.')]
assert [s[:3] for s in lines]==[s[:3] for s in rc.lines]
rc.lines=lines
rs=float(next(s[3] for s in lines if s[0]=='Rserie'))
step,cap=map(float,sys.argv[1:])
v=rc.sim(rs,step,cap)
with open('../184-fronts/RC-174-0.125-1.0.csv') as f:ref=list(csv.DictReader(f,delimiter=';'))
assert len(ref)==len(v)==11
with open(f'Pas-{step}-{cap}.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Signal H174_nom_V H219_V Garde_mV'.split())
 for r,t in zip(ref,v):w.writerow([r['Signal'],r['V'],t,1000*(t-2.705)])
print(step,cap,v[4],v[10])
