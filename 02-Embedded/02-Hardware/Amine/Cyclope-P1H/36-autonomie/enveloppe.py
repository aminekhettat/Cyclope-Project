"""Calcul inverse. Budget TX par trame, durée d’acquisition et repos fixés."""
import sys,csv,itertools,numpy as np
sys.path.insert(0,'../06-aluminium')
import modele as m
target=3.2
burst=3.3*.858/.84
with open('budget.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('arch plaque air cellule_mOhm faisceau_mOhm soc_entree ips capture_ms repos_mA limite_C U_min SOC_min electrique_ms peau_ms local_ms facade_ms borne_ms contrainte'.split())
 for arch,plate,air in itertools.product('RAB',['nu','plan','court'],[25,35]):
  g,_,bc=m.network(arch,plate,8,True)
  z=np.linalg.inv(g)
  idle=z@bc@np.array([air,34.])
  for cell,wire,q0,fps,ms,rest in itertools.product([120,400],[30,70],[.6,.8,1.],[5,10],[15,40],[5,20]):
   rs=m.arch[arch][0]
   common=.04+wire*.001
   r=cell*.001+common+rs
   u=target+r*burst/target
   qmin=np.interp(u,[3.1,3.43,3.62,3.81,4.2],[0,.1,.3,.65,1.])
   # Durée TX totale t en ms, dont la première tranche de 100 us au pic.
   frame=1000/fps
   power=np.array([.74,burst,1.184,rest*.0037])
   current=power/target
   thermal=z[:,[0,1,2,6]]@np.array([.35*power+common*current**2,.65*power,rs*current**2,.001*cell*current**2])
   base=np.array([ms,.1,0,frame-ms-.1])/frame
   diff=np.array([0,0,1,-1])/frame
   # 1.25 Ah × 0.8 = 1 Ah. Une seule hypothèse de capacité utile.
   max_i=(q0-qmin)/2
   electric=.1+(max_i-current@base)/(current@diff)
   for threshold in (35.56,37.35):
    slope=thermal@diff
    assert np.all(slope[[3,4,5]]>0)
    slope[7]=1
    bounds=.1+(threshold-idle-thermal@base)/slope
    # enveloppe de régime établi. À 35°C, borner aussi l'état initial par le maximum de la frontière et de l'air.
    hot=z@bc@np.array([air,max(34,air)])
    if air>34:bounds=.1+(threshold-hot-thermal@base)/slope
    sol={'trame':frame-ms,'batterie':electric,'peau':bounds[5],'local':bounds[4],'facade':bounds[3]}
    key=min(sol,key=sol.get)
    w.writerow([arch,plate,air,cell,wire,q0,fps,ms,rest,threshold,round(u,5),round(qmin,5),*[round(sol[k],4) for k in ('batterie','peau','local','facade',key)],key])
with open('budget.csv') as f:
 a=list(csv.DictReader(f,delimiter=';'))
 assert len(a)==3456
 for r in a:
  if r['arch']=='B' and r['air']=='35' and r['cellule_mOhm']=='400' and r['faisceau_mOhm']=='70' and r['soc_entree']=='0.8' and r['limite_C']=='37.35' and r['capture_ms']=='15':
   print(*[r[k] for k in 'plaque ips repos_mA electrique_ms peau_ms local_ms facade_ms borne_ms contrainte'.split()])
