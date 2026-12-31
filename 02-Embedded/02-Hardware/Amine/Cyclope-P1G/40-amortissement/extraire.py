import pcbnew as k,sys,numpy as np,shapely as sh
from pathlib import Path
b=k.LoadBoard(str(Path(sys.argv[1])/'Principal.kicad_pcb'))
def xy(v):return [round(x*20)-base for x,base in zip(k.ToMM(v),(1580,1260))]
def net(t):return t.GetNetname().split('/')[-1] or '-'
pads={}
for f in b.GetFootprints():
 for pad in f.Pads():
  via=pad.GetAttribute() in (k.PAD_ATTRIB_PTH,k.PAD_ATTRIB_NPTH)
  z=2 if via else int(pad.IsOnLayer(k.B_Cu) and not pad.IsOnLayer(k.F_Cu))
  r=pad.GetBoundingBox()
  print('O',net(pad),z,r.GetLeft()/50000-1580,r.GetTop()/50000-1260,r.GetRight()/50000-1580,r.GetBottom()/50000-1260,int(via))
  pads[f.GetReference()+'.'+pad.GetNumber()]=(net(pad),*xy(pad.GetPosition()),z)
for t in b.GetTracks():
 if isinstance(t,k.PCB_VIA):print('W' if t.GetDrillValue()<=150000 else 'V',net(t),*xy(t.GetPosition()))
 else:
  z={k.F_Cu:0,k.B_Cu:1,k.In2_Cu:3,k.In5_Cu:4}.get(t.GetLayer(),2)
  print('T',net(t),z,*xy(t.GetStart()),*xy(t.GetEnd()),t.GetWidth()/100000)
for i in range(3):
 for u,v in [('U302.'+str(i+2),f'R{315+i}.1'),(f'R{315+i}.2','U4.'+str([12,18,17][i]))]:
  a,c=pads[u],pads[v];assert a[0]==c[0]
  print('L',*a,*c[1:])
for pair in ['U201.6 C202.1','U203.3 C211.1','C211.1 R210.2','R210.2 R206.1','U302.6 R311.1','R311.1 U4.19','U203.5 C206.1','C206.1 TP15.1','U203.5 J2.4','U201.6 U202.1','U202.1 C203.1','U202.1 U203.1','U203.1 C205.1']:
 a,c=[pads[x] for x in pair.split()];assert a[0]==c[0]
 print('L',*a,*c[1:])
for p in ['U302.1','U203.2','C203.2','C206.2','R302.2']:
 print('P',*pads[p])
print('R BAT')
for l in Path('guides.txt').read_text().splitlines():
 t,n,*v=l.split()
 if t=='T':print(t,n,*v[:-1],float(v[-1])/100)
 else:print('W',n,*v)
