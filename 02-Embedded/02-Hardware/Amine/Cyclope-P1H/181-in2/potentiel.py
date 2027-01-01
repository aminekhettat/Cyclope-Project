"""Étude en mémoire des couloirs In2. Les polygones d’enveloppe ne sont pas un routage."""
import sys
sys.path.insert(0,'../179-diagonale')
from essai179 import *
from largeur import axes
import cuivre4
original=cuivre4.copper
b=load(Path('../179-diagonale')/dest)
layers,holes,pads=original(b,'AL1')
plan=original(b,'V33')[0][2]
# Conserver la projection déjà couverte des pistes au dos, y compris les demi-largeurs.
traces=[]
for t in b.GetTracks():
 if t.GetLayer()!=k.B_Cu or isinstance(t,k.PCB_VIA) or t.GetNetname() in ['V33','GND','AL1']:continue
 traces.append(LineString([xy(t.GetStart()),xy(t.GetEnd())]).buffer(t.GetWidth()/2e6))
prot=sh.union_all(traces).intersection(plan)
box=sh.box(77.01,63.51,127.49,82.04)
def enveloppe(mode):
 rows=[];extra=[]
 for t,p,w in axes(b,'AL1',k.In2_Cu,pl=mode=='Fixe'):
  old=t.GetWidth()/1e6
  for a,c,um in zip(p,p[1:],w):
   seg=LineString([a,c])
   width=old
   for u in range(int(um),int(round(old*1000)),-20):
    shape=seg.buffer(u/2000,quad_segs=12)
    if not box.covers(shape):continue
    if mode=='Protege' and shape.distance(prot)<.205:continue
    width=u/1000;extra.append(shape);break
   rows.append([*xy(t.GetStart()),*xy(t.GetEnd()),a.x,a.y,c.x,c.y,old,width,seg.length])
 with open(mode+'-axes.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('X0 Y0 X1 Y1 x y u v Initial_mm Possible_mm L_mm'.split());w.writerows(rows)
 if not extra:return layers[2]
 return sh.union_all([layers[2],*extra],grid_size=.00001).difference(sh.union_all(holes)).simplify(.0008)
if __name__=='__main__':
 mode=sys.argv[1]
 new=enveloppe(mode)
 assert new.is_valid
 extra=new.difference(layers[2])
 print('surface',extra.area,'V33 recouvert',extra.intersection(plan).area,flush=True)
 copper_new=[*layers];copper_new[2]=new
 cuivre4.copper=lambda board,n:(copper_new,holes,pads)
 init()
 try:row,=analyse(b,'AL1',cases['AL1'],.04)
 finally:g.finalize()
 print(mode,row)
 assert float(row[13])<1e-7
 with open(mode+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n')
  w.writerow('Mode Aire_ajout_mm2 Recouvre_V33_mm2 R20_mOhm In2_mOhm Noeuds Residu_A'.split())
  w.writerow([mode,extra.area,extra.intersection(plan).area,row[6],row[9],row[5],row[13]])
