from examiner import *
from chercher import index,window
from largeur import axes
b=load(base)
idx=index(b)
with open('Passages.csv','w') as stream:
 w=csv.writer(stream,delimiter=';',lineterminator='\n')
 w.writerow('Debut Fin Couche Largeur Jeu Bord Contour Direct'.split())
 for p,q,l in [((79.7,64.8),(82.6,65.05),k.F_Cu),((104.05,67.25),(108.45,69.85),k.In2_Cu),((79.7,64.8),(87.85,63.85),k.In2_Cu),((87.85,63.85),(117.7,71.7),k.In2_Cu)]:
  for m in [.152,.112]:
   for width in [.13,.16,.18,.20,.24,.28,.32,.4]:
    r=window(idx,'AL1',l,p,q,width,.302,m)
    w.writerow([p,q,b.GetLayerName(l),width,m,.302,int(r is not None),int(r is not None and r.covers(LineString([p,q])))])
    if r is not None:print(p,q,width,m)
for t,pts,widths in axes(b,'AL1',k.In2_Cu,False):
 print(xy(t.GetStart()),t.GetWidth()/1e6,min(widths),max(widths))
