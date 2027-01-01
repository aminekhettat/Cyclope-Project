import sys
sys.path.insert(0,"../158-retours")
from ports import *
if __name__=='__main__':
 net,step=sys.argv[1:]
 rev="217";path=os.environ["PCB"]
 b=k.LoadBoard(path+'/Cyclope.kicad_pcb')
 k.ZONE_FILLER(b).Fill(b.Zones())
 Z={};tests=ports.get(net,cases[net])
 if net=="GND":tests=tests+[("R95","R95.2","U1.41")]
 if net=="DOVDD":tests=tests+[(n,"U151.6",n+(".1" if n=="R110" else ".2")) for n in ("R24","R25","R38","R39","R110")]
 init()
 try:rows=list(analyse(b,net,tests,float(step),Z,thick=(35,35,35,35)))
 finally:g.finalize()
 assert max(float(r[13]) for r in rows)<1e-7
 keys=[r[0] for r in tests]
 z=np.array([[Z[i,j] for j in keys] for i in keys])
 assert np.allclose(z,z.T,rtol=0,atol=1e-6)
 assert np.linalg.eigvalsh(z).min()>-1e-6
 assert np.max(abs(z.diagonal()-[r[6] for r in rows]))<1e-6
 name=rev+'-'+net+'-'+step
 with open(name+'.csv','x') as out:
  w=csv.writer(out,delimiter=';',lineterminator='\n')
  w.writerow(['Port','Plus','Moins','Noeuds','Residuel_A','P_mW',*keys])
  for row,values in zip(rows,z):
   w.writerow([row[1],row[2],row[3],row[5],row[13],round(sum(row[7:12]),6),*np.round(values,8)])
 print(name,len(keys),rows[0][5],flush=True)
