"""Extension du solveur de H156 pour conserver les tensions aux autres ports."""
import sys
sys.path.insert(0,'../156-distribution')
from cuivre4 import *
def analyse(b,net,tests,h,Z,thick=(35,18,18,35),plating=18):
 area,holes,pads=copper(b,net)
 # Unions de degrés de liberté pour les surfaces de contact et les anneaux.
 coords=[];ele=[];fl=[];ring=defaultdict(list);contact=defaultdict(list);offset=0
 terms=set(w for _,a,z in tests for w in a.split()+z.split())
 for j,s in enumerate(area):
  if s.is_empty:continue
  pts,t=mesh(s,h)
  coords.append(pts);ele.append(t+offset);fl.extend([j]*len(t))
  for name in terms:
   assert name in pads,name
   for layer,shape in pads[name]:
    if layer==j:
     ids=np.flatnonzero(sh.intersects_xy(shape.buffer(.0008),*pts.T))
     assert len(ids),name
     contact[name].extend(ids+offset)
  for n,o in enumerate(holes):
   ids=np.flatnonzero(sh.intersects_xy(o.buffer(.001),*pts.T))
   assert len(ids)>=6,(net,n,j,len(ids))
   ring[n,j]=ids+offset
  offset+=len(pts)
 xy0=np.concatenate(coords);el=np.concatenate(ele);fl=np.asarray(fl)
 # Union transitive, notamment pour le pad thermique du WROOM.
 groups=[*ring.values(),*contact.values()]
 src=np.concatenate([np.full(len(q),q[0]) for q in groups]);dst=np.concatenate(groups)
 count,mapping=connected_components(coo_matrix((np.ones(len(src)),(src,dst)),shape=(offset,offset)),directed=False)
 rho=.01724
 sheet=np.array(thick)[fl]/rho
 K,grad,ar=stiffness(xy0,el,sheet)
 assert abs(sum(s.area for s in area)-ar.sum())<.0001
 dof=mapping[el]
 rows=np.repeat(dof,3,axis=1).ravel();cols=np.tile(dof,(1,3)).ravel()
 M=coo_matrix((K.ravel(),(rows,cols)),shape=(count,count)).tocsc()
 links=[]
 for n,o in enumerate(holes):
  for j,dz in enumerate((.13,.74,.13)):
   a,z=[mapping[ring[n,l][0]] for l in (j,j+1)]
   R=rho*dz/(plating*o.length)
   links.append((a,z,R))
 if links:
  i,j,r=np.array(links).T;i=i.astype(int);j=j.astype(int)
  M+=coo_matrix((np.r_[1/r,1/r,-1/r,-1/r],(np.r_[i,j,i,j],np.r_[i,j,j,i])),shape=M.shape).tocsc()
 nc,cc=connected_components(M,directed=False)
 # Une référence arbitraire par îlot. Aucun courant autorisé entre îlots.
 anchors=np.unique(cc,return_index=True)[1]
 keep=np.ones(count,bool);keep[anchors]=False
 lu=splu(M[keep][:,keep],permc_spec='COLAMD',diag_pivot_thresh=0,options={'SymmetricMode':True})
 for label,source,sink in tests:
  I=np.zeros(count)
  for sign,names in ((1,source.split()),(-1,sink.split())):
   for name in names:I[mapping[contact[name][0]]]+=sign/len(names)
  assert len(set(cc[I!=0]))==1,(net,label,'circuit ouvert')
  V=np.zeros(count);V[keep]=lu.solve(I[keep])
  residual=np.max(np.abs(M@V-I))
  field=np.einsum('ti,tij->tj',V[dof],grad)
  current=np.linalg.norm(field,axis=1)*sheet
  heat=ar*current**2/sheet
  viaI=[(V[a]-V[z])/r for a,z,r in links]
  barrels=sum(v*v*r for v,(_,_,r) in zip(viaI,links))
  R=V@I
  assert R>0 and residual<1e-7 and abs(heat.sum()+barrels-R)<1e-8,(R,residual)
  for name,plus,minus in tests:
   def terminal(group):
    return sum(V[mapping[contact[t][0]]] for t in group.split())/len(group.split())
   Z[name,label]=(terminal(plus)-terminal(minus))*1000
  for j in range(4):
   subset=np.flatnonzero(fl==j)
   if len(subset):
    idx=subset[np.argmax(current[subset])]
    loc=xy0[el[idx]].mean(axis=0)
    points.append([net,label,j,*loc,current[idx],heat[subset].sum()*1000])
  for idx,v in enumerate(viaI):
   hole=holes[idx//3]
   barrels_table.append([net,label,idx//3,idx%3,hole.centroid.x,hole.centroid.y,hole.length,v,links[idx][2]*1000])
  yield [net,label,source,sink,h,len(xy0),round(R*1e3,6),*[round(heat[fl==j].sum()*1e3,6) for j in range(4)],round(barrels*1e3,6),round(max(map(abs,viaI),default=0),6),f'{residual:.3g}',nc]
logic=['U95','U96','U97','U109','U161']
ports={n:list(cases[n]) for n in ('DOVDD','V33','VSYS','GND')}
ports['GND'].append(('ldo','U153.2','U3.8'))
for u in logic:
 ports['DOVDD'].append((u,'U151.6',u+('.1' if u in logic[:3] else '.5')))
 ports['GND'].append((u,u+('.6' if u in logic[:3] else '.3'),'U1.41'))
 if u in logic[:3]:ports['V33'].append((u,'U3.6',u+'.11'))
def save(s,head,rows):
 with open(prefix+s+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(head.split());w.writerows(rows)
if __name__=='__main__':
 process,net,step=sys.argv[1:]
 prefix=process+'-'+net+'-'+step+'-'
 points=[];barrels_table=[]
 b=k.LoadBoard(os.environ['PCB']+'/Cyclope.kicad_pcb')
 k.ZONE_FILLER(b).Fill(b.Zones())
 tests=ports.get(net,cases[net])
 if net=='GND':tests=tests+[('R95','R95.2','U1.41')]
 if net=='DOVDD':tests=tests+[(n,'U151.6',n+('.1' if n=='R110' else '.2')) for n in ('R24','R25','R38','R39','R110')]
 # Sensibilités globales de conductance. Aucune largeur modifiée dans KiCad.
 inner={'J':14,'P':30}[process]
 Z={};init()
 try:rows=list(analyse(b,net,tests,float(step),Z,thick=np.array([30,inner,inner,30])*.8,plating=15*.60/1.1))
 finally:g.finalize()
 keys=[t[0] for t in tests]
 z=np.array([[Z[i,j] for j in keys] for i in keys])
 assert np.allclose(z,z.T,rtol=0,atol=1e-6) and np.linalg.eigvalsh(z).min()>-1e-6
 assert np.max(abs(z.diagonal()-[r[6] for r in rows]))<1e-6
 save('Z','Port Plus Moins Noeuds Residuel_A P_mW '+' '.join(keys),[[r[1],r[2],r[3],r[5],r[13],sum(r[7:12]),*zz] for r,zz in zip(rows,z)])
 save('Feuilles','Net Port Couche X_mm Y_mm Densite_A_mm_par_A P_mW_par_A2',points)
 if barrels_table:save('Tubes','Net Port Index Etage X_mm Y_mm Perimetre_mm I_par_A R_mOhm',barrels_table)
 print(prefix,len(keys),rows[0][5],flush=True)
