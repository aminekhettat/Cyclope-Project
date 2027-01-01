"""Choisir une seule portion renforcée par segment AL1, sans ajout de via."""
from sections import *
sys.path.insert(0,'../157-camera')
from cuivre import pins,vias
from controle import drc,run
import json
dest=Path('Renfort')
def choix(p,w,old):
 # Gain de résistance rectiligne approché par le nombre de carrés épargnés.
 best=(0,0,0,0)
 pitch=p[0].distance(p[1])
 for width in range(600,old+59,-20):
  start=0
  for i,ok in enumerate([*(w>=width),False]):
   if ok:continue
   length=(i-start)*pitch
   if length>=.4 and (not start or start*pitch>=.15) and (i==len(w) or (len(w)-i)*pitch>=.15):
    best=max(best,(length*1000*(1/old-1/width),start,i,width))
   start=i+1
 return best
def make():
 with tempfile.TemporaryDirectory() as d:
  folder=Path(d)/'pcb'
  shutil.copytree(src,folder)
  b=k.LoadBoard(str(folder/file))
  pose=pins(b);holes=vias(b)
  plans={n:copper(b,n)[0] for n in ('GND','V33','DOVDD','VSYS','BAT','AL2','DVDD','VIN_D','AVDD')}
  rows=[]
  for net,l,t,p,w,old in list(calc(b,['AL1'])):
   gain,i,j,width=choix(p,w,old)
   if gain<.5:continue
   def pt(q):return k.VECTOR2I(round(q.x*1e6),round(q.y*1e6))
   a,c=k.VECTOR2I(t.GetStart()),k.VECTOR2I(t.GetEnd())
   x=pt(p[i]) if i else a
   y=pt(p[j]) if j<len(w) else c
   for first,last in [(a,x),(y,c)]:
    if xy(first)==xy(last):continue
    s=k.PCB_TRACK(b);s.SetLayer(l);s.SetNet(t.GetNet());s.SetWidth(t.GetWidth())
    s.SetStart(first);s.SetEnd(last);b.Add(s)
   t.SetStart(x);t.SetEnd(y);t.SetWidth(width*1000)
   rows.append([net,b.GetLayerName(l),*xy(a),*xy(c),*xy(x),*xy(y),old,width,round(gain,4)])
  b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
  k.SaveBoard(str(folder/file),b)
  b=k.LoadBoard(str(folder/file))
  assert len(pose)==166 and pins(b)==pose and len(holes)==319 and vias(b)==holes
  for n,before in plans.items():
   diff=sum(x.symmetric_difference(y).area for x,y in zip(before,copper(b,n)[0]))
   if diff>1e-8:print(n,diff)
   assert diff<1e-6
  with open('Segments.csv','w') as f:
   writer=csv.writer(f,delimiter=';',lineterminator='\n')
   writer.writerow('Net Couche x0 y0 x1 y1 debut_x debut_y fin_x fin_y Avant_um Apres_um Carres_epargnes'.split())
   writer.writerows(sorted(rows))
  print(len(rows))
  shutil.copytree(src,dest,dirs_exist_ok=True)
  shutil.copy(folder/file,dest/file)
def check(mode):
 with tempfile.TemporaryDirectory() as d:
  folder=Path(d)/'pcb'
  shutil.copytree(dest,folder)
  path=Path(mode+'.json')
  if mode=='erc':
   run('sch','erc','--format=json','-o',path,folder/'Cyclope.kicad_sch')
   assert not any(s['violations'] for s in json.loads(path.read_text())['sheets'])
   return
  if mode!='reference':
   for ext in ('pro','dru'):
    f=folder/('Cyclope.kicad_'+ext)
    shutil.copy(Path('../155-serigraphie/essai')/f.name,f)
   if mode in ('1016','110'):f.write_text(f.read_text().replace('0.10mm','0.1016mm' if mode=='1016' else '0.11mm'))
  print(drc(folder/file,path))
if __name__=='__main__':
 if sys.argv[1]=='carte':make()
 else:check(sys.argv[1])
