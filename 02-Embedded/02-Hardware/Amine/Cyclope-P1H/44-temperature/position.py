from trajet import *
import numpy as np
obs=dict(obstacles())
def jeu(j,b):
 return max(max(b[2*k]-j[2*k+1],j[2*k]-b[2*k+1]) for k in range(3))
b=dict(obs,Flanc=[0,100,7,8,-14.5,14.5],Carte=[9,51,3.3,4.3,-12,7])
with open('positions.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['dx','dz','jeu_min','élément'])
 for dx in range(-50,21,5):
  for dz in range(-40,31,2):
   x=22+dx/10;z=-.4+dz/10
   j=[x-2.15,x+2.15,4.3,5.7,z-3.9,z+3.9]
   g,name=min((jeu(j,v),k) for k,v in obs.items())
   if g>0:
    p=np.array([pts(i,6.4,-.35) for i in range(5)])
    p[:,:,0]+=dx/10*np.clip((40-p[:,:,0])/15,0,1)
    p[:,:,2]+=dz/10
    for k,v in b.items():
     if jeu([j[1],54,5,6.4,z-3.5,z+3],v)>1:continue
     lo,hi=np.array(v).reshape(3,2).T
     r=np.linalg.norm(np.maximum(0,np.maximum(lo-p,p-hi)),axis=2).min()-.343
     if r<g:g,name=r,'fil '+k
   w.writerow([dx/10,dz/10,round(g,4),name])
