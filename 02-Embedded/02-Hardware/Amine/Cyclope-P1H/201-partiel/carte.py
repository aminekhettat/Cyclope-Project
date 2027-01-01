from espace import *
dest=Path('Partiel')
essai.dest=dest
def faire():
 b=load(base)
 plan=copper(b,'V33')[0][2]
 rows=[]
 for l in [k.In2_Cu,k.F_Cu]:
  for t,p,w in list(axes(b,'DVDD',l)):
   if l!=k.In2_Cu or p[0].y!=68 or p[-1].y!=68 or p[-1].x-p[0].x<4:continue
   old=t.GetWidth()//1000
   pitch=p[0].distance(p[1]);n=len(w)
   best=(0,0,0,0)
   for size in range(600,old+49,-20):
    i=0
    for j,ok in enumerate([*(w>=size),False]):
     if ok:continue
     length=pitch*(j-i)
     if length>=.35 and i!=1 and j!=n-1:
      seg=LineString([p[i],p[j]])
      gain=length*(1000/old-1000/size)
      if l!=k.In2_Cu or seg.distance(plan)>=.158+size/2000:
       best=max(best,(gain,i,j,size))
     i=j+1
   gain,i,j,size=best
   if gain<.5:continue
   def pt(q):return k.VECTOR2I(round(q.x*1e6),round(q.y*1e6))
   x,y=pt(p[i]),pt(p[j])
   for a,c in [(t.GetStart(),x),(y,t.GetEnd())]:
    if xy(a)==xy(c):continue
    s=k.PCB_TRACK(b);s.SetLayer(l);s.SetNet(t.GetNet());s.SetWidth(t.GetWidth())
    s.SetStart(a);s.SetEnd(c);b.Add(s)
   t.SetStart(x);t.SetEnd(y);t.SetWidth(size*1000)
   rows.append([b.GetLayerName(l),*xy(x),*xy(y),old,size,gain])
 assert len(rows)==1 and rows[0][1:5]==[83.7,68.,88.3,68.]
 b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
 print('V33 diff',plan.symmetric_difference(copper(b,'V33')[0][2]).area,flush=True)
 with open('Segments.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Couche X Y U V Avant_um Apres_um Gain_carres'.split());w.writerows(sorted(rows))
 with tempfile.TemporaryDirectory() as d:
  cp=Path(d)/'pcb'
  shutil.copytree(base,cp);k.SaveBoard(str(cp/file),b)
  shutil.copytree(base,dest,dirs_exist_ok=True);shutil.copy(cp/file,dest/file)
if __name__=='__main__':
 if sys.argv[1]=='carte':faire()
 else:essai.check(sys.argv[1])
