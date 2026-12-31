"""Conserver les douze cas de H06. Varier uniquement la liaison blindage-plaque."""
from pathlib import Path
import csv,re,sys
def read(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
gaps=read('contact')
area=float(gaps[0]['surface_mm2'])
cases=[('H06',3.52777777778)]
for s,t,air in [('cale_ajustée',1.2,0),('air_100um',1.1,.1),('air_max',1.1,max(float(i['résiduel_pad_mm']) for i in gaps))]:
    cases.append((s,2+1e3*(t/3+air/.026)/area))
deck=Path('../06-aluminium/aluH06.cir').read_text()
deck=deck.replace('3.52777777778','rij').replace('Va amb', '.step param rij list '+' '.join(f'{v:.10g}' for s,v in cases)+'\nVa amb')
assert deck.count('rij')==7
Path('contactH20.cir').write_text(deck)
if len(sys.argv)==1:sys.exit()
log=Path('contactH20.log').read_text()
assert 'Total elapsed time' in log and 'Error:' not in log
steps=[dict((k,float(v)) for k,v in re.findall(r'(\w+)=(\S+)',line)) for line in log.splitlines() if line.startswith('.step ')]
assert len(steps)==48
vals=[]
for block in log.split('Measurement: ')[1:]:
    values=[float(l.split()[1]) for l in block.splitlines() if l.strip() and l.split()[0].isdigit()]
    assert len(values)==48
    vals.append(values)
assert len(vals)==8
with open('temperatures.csv','w') as f:
    w=csv.writer(f,delimiter=';',lineterminator='\n')
    w.writerow('arch fonctionnement plaque cas R_K_W PCB blindage jonction façade local peau cellule alu'.split())
    for i,st in enumerate(steps):
        j=int(st['idx'])
        label=min(cases,key=lambda p:abs(p[1]-st['rij']))
        assert abs(label[1]-st['rij'])<.001
        w.writerow(['RAB'[j//4],['charge','porté'][j%2],['non','oui'][j%4//2],label[0],round(st['rij'],4),*[round(v[i],4) for v in vals]])
