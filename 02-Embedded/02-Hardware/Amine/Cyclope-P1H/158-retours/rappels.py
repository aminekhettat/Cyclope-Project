"""Ajouter les cinq points de charge réels des rappels sans toucher à la géométrie."""
from ports import *
rev,step=sys.argv[1:]
b=k.LoadBoard(('../157-camera/Essai' if rev=='157' else '../156-distribution/Angle')+'/Cyclope.kicad_pcb')
k.ZONE_FILLER(b).Fill(b.Zones())
tests=ports['DOVDD']+[(n,'U151.6',n+('.1' if n=='R110' else '.2')) for n in ('R24','R25','R38','R39','R110')]
z={}
init()
try:rows=list(analyse(b,'DOVDD',tests,float(step),z))
finally:g.finalize()
labels=[t[0] for t in tests]
a=np.array([[z[i,j] for j in labels] for i in labels])
assert abs(a-a.T).max()<1e-6 and np.linalg.eigvalsh(a).min()>-1e-6
with open('Rappels-'+rev+'-'+step+'.csv','x') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Port','Contact','P_mW','Residuel_A',*labels])
 for r,line in zip(rows,a):w.writerow([r[1],r[3],round(sum(r[7:12]),6),r[13],*np.round(line,8)])
print(rev,step,len(labels))
