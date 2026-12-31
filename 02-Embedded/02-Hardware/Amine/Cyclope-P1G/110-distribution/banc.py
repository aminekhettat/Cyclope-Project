from pathlib import Path
import csv
rows=list(csv.DictReader(open('plans.csv'),delimiter=';'))
assert len(rows)==6
for net,tension,courants in [('BAT',3.5,'.5 1 1.5'),('V33',3.3,'.15 .35 .6'),('VIO',1.8,'.02 .05 .1')]:
 a,b=[r['carres'] for r in rows if r['net']==net]
 s=Path('../109-quatre-couches/bat109.cir').read_text()
 s='P1G110 '+net+' In2 prescribed load\n'+s.split('\n',1)[1]
 s=s.replace('25.73929,26.09277',b+','+a).replace('pi*.15*18','pi*.20*18').replace('.5 1 1.5',courants)
 s=s.replace('Vpack src 0 3.5\nRcell src j 220m','Vsource j 0 '+str(tension)).replace('PWL(0 .05 20u .05','PWL(0 0 20u 0').replace('301u .05','301u 0')
 Path(net.lower()+'110.cir').write_text(s)
