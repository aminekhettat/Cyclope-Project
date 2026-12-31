"""Recherche discrète de cellules de marquage sans déplacer les composants."""
from verifier import *
import subprocess,re
from collections import Counter
import itertools
from shapely.geometry import MultiLineString
from functools import lru_cache
def cells(board,path):
 verify(board)
 info={r:float(w) for r,_,w,*_ in read('../69-surface/largeurs.csv')}
 obj=dict(o.fp)
 brand=['BLIND SYSTEMS','Cyclope GEN3','REV P1H']
 geometries={s:o.available(s,'P1E') for s in o.faces}
 for g in geometries.values():sh.prepare(g)
 # Rectangle englobant des segments rendu par KiCad, origine au centre du texte.
 @lru_cache(None)
 def ink(r,s,ang):
  text=k.PCB_TEXT(board)
  text.SetText(r);text.SetLayer(o.faces[s]);text.SetMirrored(s=='B')
  text.SetTextThickness(150000);text.SetTextSize(k.VECTOR2I_MM(info.get(r,1.1),1))
  text.SetTextAngle(k.EDA_ANGLE(ang,k.DEGREES_T))
  shape=text.GetEffectiveTextShape()
  pts=[(int(x)/1e6,-int(y)/1e6) for x,y in re.findall(r'VECTOR2I\( *(-?\d+), *(-?\d+)\)',shape.Format())]
  assert pts and len(pts)==shape.Size()*2
  return sh.MultiPoint(pts).bounds
 @lru_cache(None)
 def candidates(s,w,h):
  # Carte discrétisée au pas de 0,10 mm. Filtre des quatre coins puis contrôle intégral.
  x,z=np.meshgrid(np.arange(9.3,50.8,.1),np.arange(-13.1,6.8,.1))
  x=x.flatten();z=z.flatten()
  free=geometries[s]
  for a,d in itertools.product((-.5,.5),repeat=2):
   good=sh.contains_xy(free,x+w*a,z+h*d)
   x,z=x[good],z[good]
  ok=sh.covers(free,sh.box(x-w/2,z-h/2,x+w/2,z+h/2))
  return x[ok],z[ok]
 pool={}
 for r in sorted(obj)+brand:
  options=[]
  for s in (o.faces if r in brand else [o.face(obj[r])]):
   for angle in (0,90):
    a,d,A,D=ink(r,s,angle)
    w,h=round(A-a+.152,6),round(D-d+.152,6)
    x,z=candidates(s,w,h)
    if not len(x):continue
    if r in brand:cost=np.zeros(len(x))+angle/200
    else:
     origin=xy(obj[r].GetPosition())
     if r=='U4':body=box(19,-12.25,37,6.75)
     else:body=o.rect(obj[r].GetBoundingBox(False,False))
     distance=sh.distance(body,sh.points(x,z))
     cost=distance+.04*np.hypot(x-origin[0],z-origin[1])+angle/450
     cost[distance>3.0]=1e6
    seen=set()
    for i in np.argsort(cost,kind='stable'):
     tile=(round(x[i]*3),round(z[i]*3))
     if tile in seen:continue
     seen.add(tile)
     if cost[i]>1e5:break
     options.append((round(cost[i],5),s,angle,round(x[i]-(a+A)/2,6),round(z[i]-(d+D)/2,6),round(x[i],5),round(z[i],5),w,h))
  pool[r]=sorted(options)
 def overlaps(u,v):
  return u[1]==v[1] and abs(u[5]-v[5])<(u[7]+v[7])/2+.15 and abs(u[6]-v[6])<(u[8]+v[8])/2+.15
 selected={}
 for r in sorted(pool,key=lambda key:(key!='J3',key not in brand,key not in o.fixed,len(pool[key]),key)):
  for opt in pool[r]:
   if not any(overlaps(opt,other) for other in selected.values()):
    selected[r]=opt;break
 rows=[]
 for r,opts in pool.items():
  if r not in selected:
   rows.append([r,'Conflit' if opts else 'Sans cellule',len(opts),'','','','',''])
   continue
  _,s,angle,x,z,*_=selected[r]
  if r in brand:
   text=k.PCB_TEXT(board);text.SetText(r);board.Add(text)
  else:text=obj[r].Reference()
  text.SetVisible(True);text.SetLayer(o.faces[s]);text.SetMirrored(s=='B')
  text.SetTextAngle(k.EDA_ANGLE(angle,k.DEGREES_T))
  text.SetTextThickness(150000);text.SetTextSize(k.VECTOR2I_MM(info.get(r,1.1),1))
  text.SetPosition(pos(float(x),float(z)))
  rows.append([r,'Position',len(opts),s,x,z,angle,info.get(r,1.1)])
 write('marquage','Inscription État Candidats_retenus Face X_mm Z_mm Angle_deg Largeur_mm',rows)
 print(Counter(r[1] for r in rows))
 k.SaveBoard(str(path),board)
 command=['kicad-cli','pcb','drc','--schematic-parity','--all-track-errors','--format','json','-o','resultat.json',path.name]
 subprocess.run(command,cwd=path.parent,check=True,capture_output=True)
 import json
 report=json.loads((path.parent/'resultat.json').read_text())
 errors=Counter((d['type'],d['severity']) for d in report['violations'])
 print(errors)
 write('drc','Rubrique Sévérité Nombre',[[t,s,n] for (t,s),n in sorted(errors.items())]+[['Non_connectés','error',len(report['unconnected_items'])],['Parité','error',len(report['schematic_parity'])]])
 assert not report['schematic_parity'] and len(report['unconnected_items'])==235
 assert not errors,errors
 assert 'J3' in selected
 assert set(brand).union(o.fixed)<=set(selected)
 return geometries,selected
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as t:
  subprocess.run([sys.executable,'-B','projection.py',t],check=True)
  path=Path(t)/'essai/P1A.kicad_pcb'
  board=k.LoadBoard(str(path))
  from vue import draw
  from bilan import budget
  budget(board)
  free,placements=cells(board,path)
  draw(path,free)
