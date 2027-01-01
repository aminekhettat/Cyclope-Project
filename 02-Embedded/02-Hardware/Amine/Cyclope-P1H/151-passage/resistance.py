"""Résistance de feuille locale sur In2. Frontières latérales isolantes."""
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import spsolve
import shapely
from shapely import box
from plans import test,k,csv

def squares(mask,high,low):
    assert not (high & low).any()
    n=mask.size
    grid=np.arange(n).reshape(mask.shape)
    pairs=[]
    for a,b in [(grid[:,1:],grid[:,:-1]),(grid[1:],grid[:-1])]:
        ok=mask.ravel()[a]&mask.ravel()[b]
        pairs.append((a[ok],b[ok]))
    i,j=(np.concatenate(t) for t in zip(*pairs))
    # Une conductance par côté commun à deux cellules carrées.
    G=coo_matrix((np.ones(len(i)),(i,j)),shape=(n,n)).tocsr()
    G=G+G.T
    _,labels=connected_components(G,directed=False)
    high=(high & mask).ravel()
    low=(low & mask).ravel()
    assert high.any() and low.any() and np.unique(labels[low|high]).size==1
    free=(labels==labels[high][0]) & ~(high|low)
    M=-G
    M.setdiag(np.asarray(G.sum(axis=1)).ravel())
    v=high.astype(float)
    v[free]=spsolve(M[free][:,free],-(M@v)[free])
    current=M@v
    assert abs(current.sum())<1.e-8 and np.max(np.abs(current[free]))<1.e-8
    assert abs(current[high].sum()+current[low].sum())<1.e-8
    return 1/current[high].sum()
# Rectangle de 101 colonnes, avec 100 intervalles sur 20 chemins.
r=np.ones((20,101),bool)
q=np.zeros_like(r);q[:,0]=True
assert abs(squares(r,q,q[:,::-1])-5)<1.e-9
def model(path):
    pcb=k.LoadBoard(str(Path(path)/'KiCad/Cyclope.kicad_pcb'))
    cu=test(pcb,k.In2_Cu,'V33',geometry=True).intersection(box(32.5,-11.3,39,-7))
    shapely.prepare(cu)
    centers=[(v.GetPosition().x/1e6-70,70-v.GetPosition().y/1e6) for v in pcb.GetTracks() if isinstance(v,k.PCB_VIA) and v.GetNetname()=='V33']
    def electrode(x,y):
        a,b=min(centers,key=lambda p:(p[0]-x)**2+(p[1]-y)**2)
        assert np.hypot(a-x,b-y)<.3
        return (a,b)
    left=electrode(33.65,-8.53);right=electrode(37.95,-10)
    for um in (20,10,5):
        d=um/1000
        xs=np.arange(32.5+d/2,39,d)[None,:]
        ys=np.arange(-11.3+d/2,-7,d)[:,None]
        mask=shapely.contains_xy(cu,xs,ys)
        def ring(p):return (xs-p[0])**2+(ys-p[1])**2<.20**2
        yield um,squares(mask,ring(left),ring(right))
with open('Resistance.csv','w') as stream:
    out=csv.writer(stream,delimiter=';',lineterminator='\n')
    out.writerow(['Version','Pas_um','Carres','R_20C_mOhm','R_80C_mOhm','Chute_80C_500mA_mV'])
    for name,p in [('H148','../148-clk2'),('H149','../149-rc'),('H150','../150-v33'),('H151','.')]:
        for um,n in model(p):
            res=n*1.724e-5/.018*1000
            hot=res*(1+.00393*60)
            out.writerow([name,um,*[round(x,5) for x in (n,res,hot,.5*hot)]])
            stream.flush()
