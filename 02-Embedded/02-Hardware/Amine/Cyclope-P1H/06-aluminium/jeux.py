from modele import *
def bounds(n):
 return {row['Objet']:np.array([float(row[k]) for k in ('Xmin','Xmax','Ymin','Ymax','Zmin','Zmax')]).reshape(3,2) for row in read('../01-faisabilite/'+n+'.csv')}
def distance(a,b):
 return np.linalg.norm(np.maximum(0,np.maximum(a[:,0]-b[:,1],b[:,0]-a[:,1])))
D=bounds('Integration');E=bounds('Cyclope-P1')
for key in ('Diffuseur','Retour aluminium','Pad','U4 blindage','U4 antenne'):
 assert np.allclose(E[key],D[key])
out=[]
for n,z in plates.items():
 if not z:continue
 x0,x1,z0,z1,e,p,k,r,s,b=z
 base=np.array([[x0,x1],[-1-e,-1],[z0,z1]])
 retour=np.array([[x1-e,x1],[-7,-1-e],[z0,z1]])
 if n=='plan':
  assert np.allclose(base,D['Diffuseur']) and np.allclose(retour,D['Retour aluminium'])
 for obj,box in D.items():
  if obj in ('Diffuseur','Retour aluminium','Pad'):continue
  dist=min(distance(base,box),distance(retour,box))
  out.append(dict(plaque=n,objet=obj,jeu_mm=round(dist,5)))
  if n in ('plan','court') and (dist<1 or obj in ('U4 antenne','LP112442 nominal','U4 blindage','U1')):print(n,obj,round(dist,3))
export('jeux',out)
