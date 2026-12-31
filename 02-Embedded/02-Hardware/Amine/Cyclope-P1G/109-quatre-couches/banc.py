from pathlib import Path
import csv
rows=list(csv.DictReader(open('plans.csv'),delimiter=';'))
assert len(rows)==2
a,b=[r['carres'] for r in rows]
s=Path('../30-liaisons/bat30.cir').read_text()
s=s.replace('P1G F2','P1G109 F2').replace('hum list 25 35','hum list 15.2 18').replace('if(rev,85.137,118.1957)*.001*rho*35','if(rev,'+b+','+a+')*.01724*rho').replace('pi*.20*18','pi*.15*18').replace('4*baril','2*baril')
Path('bat109.cir').write_text(s)
