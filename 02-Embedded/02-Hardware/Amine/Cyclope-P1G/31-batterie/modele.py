import csv
from pathlib import Path
data={(v,n):c for v,n,h,c,*_ in list(csv.reader(open('plans.csv'),delimiter=';'))[1:] if h=='0.05'}
def table(n):
 return 'table(rev,0,'+data['Couloir',n]+''.join(','+str(i)+','+data[v,n] for i,v in enumerate(['Partage','Couloir','Plein'],1))+')'
s=Path('../30-liaisons/bat30.cir').read_text().replace('rev list 0 1','rev list 0 1 2 3')
s=s.replace('.param cuivre={if(rev,85.137,118.1957)*.001*rho*35/(hum*fac)}','''.param nb={'''+table('BAT')+'''}
.param nv={'''+table('V33')+'''}
.param cuivre={if(rev,0.01724*(4.965686/.24/hum+nb/18),.085137*35/hum)*rho/fac}
Vreg rail 0 3.3
Rplan rail cible {.01724*nv/18*rho/fac}
Iesp cible 0 .50
.meas tran perte33 FIND V(rail,cible) AT=280u''').replace('4*baril','if(rev,2,4)*baril')
Path('distribution31.cir').write_text(s)
