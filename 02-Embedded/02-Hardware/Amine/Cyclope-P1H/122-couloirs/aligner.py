import sys
sys.path.insert(0,'../121-monocarte')
from net import *
import pcbnew as k, xml.etree.ElementTree as ET
src=Path(os.environ['TMPDIR'])/'h118cont/essai'
shutil.copytree(src/'P1A.pretty',out/'P1A.pretty',dirs_exist_ok=True)
lib=out/'Cyclope.pretty';lib.mkdir(exist_ok=True)
for i in [95,113,56]:
 for file in Path('..').glob(str(i)+'-*/KiCad/Cyclope.pretty/*.kicad_mod'):shutil.copy(file,lib)
(out/'fp-lib-table').write_text('(fp_lib_table\n'+''.join(f' (lib (name "{s}")(type "KiCad")(uri "${{KIPRJMOD}}/{s}.pretty")(options "")(descr ""))\n' for s in ['P1A','Cyclope'])+')\n')
b=k.LoadBoard(str(src/'P1A.kicad_pcb'))
assert not list(b.GetTracks())
old={}
for f in list(b.GetFootprints()):
 p=f.GetPosition();old[f.GetReference()]=(int(f.GetLayer()!=0),p.x/1e6-70,70-p.y/1e6,int(f.GetOrientationDegrees()));b.Remove(f);f.thisown=False
for a in list(b.GetDrawings())+list(b.Zones()):b.Remove(a);a.thisown=False
for n in list(b.GetNetsByNetcode().values()):
 if n.GetNetCode():b.Remove(n);n.thisown=False
def pos(x,z):return k.VECTOR2I_MM(70+float(x),70-float(z))
edge=[(6.5,7),(58,7),(58,-12.55),(37,-12.55),(37,-13.45),(6.5,-13.45)]
for u,v in zip(edge,edge[1:]+edge[:1]):
 s=k.PCB_SHAPE(b);s.SetShape(k.SHAPE_T_SEGMENT);s.SetLayer(k.Edge_Cuts);s.SetStart(pos(*u));s.SetEnd(pos(*v));s.SetWidth(50000);b.Add(s)
ns={}
for v in ET.parse('../121-monocarte/nets.xml').findall('.//net'):
 n=v.get('name');b.Add(k.NETINFO_ITEM(b,n))
 for a in v.findall('node'):ns[a.get('ref'),a.get('pin')]=n
fs={}
for r,(val,mp,c,fp) in parts.items():
 l,m=fp.split(':');folder=(out if l in ('P1A','Cyclope') else Path('/usr/share/kicad/footprints'))/(l+'.pretty')
 f=k.FootprintLoad(str(folder),m);f.SetFPID(k.LIB_ID(l,m));b.Add(f);f.thisown=False
 f.SetExcludedFromBOM(False);f.SetReference(r);f.SetValue(val);f.SetDNP(r=='R33');f.SetPath(k.KIID_PATH('/'+uid('root')+'/'+uid('f'+str(page[r]))+'/'+uid(r)))
 f.Value().SetVisible(False);t=f.Reference();t.SetVisible(True);t.SetTextSize(k.VECTOR2I_MM(.8,.8));t.SetTextThickness(120000)
 fs[r]=f
 for p in f.Pads():
  i=p.GetNumber()
  if not i:continue
  name,ty,_=pins[r][i];p.SetNet(b.FindNet(ns[r,i]));p.SetPinFunction(name);p.SetPinType(ty)
def move(r,h,x,z,a):
 f=fs[r];f.SetPosition(pos(x,z))
 if (f.GetLayer()!=0)!=h:f.Flip(f.GetPosition(),k.FLIP_DIRECTION_LEFT_RIGHT)
 f.SetOrientationDegrees(a)
def box(f):
 q=f.GetBoundingBox() if isinstance(f,k.PAD) else f.GetBoundingBox(False,False)
 return [round(v,4) for v in (q.GetLeft()/1e6-70,q.GetRight()/1e6-70,70-q.GetBottom()/1e6,70-q.GetTop()/1e6)]
fixed=dict(J1=(1,45,-8.35,180),J2=(1,16.55,-2.25,90),J3=(1,23.05,-.7,0),U4=(0,28,.3,0),D9=(0,8.5,0,90))
for r in ['SW1','SW2','SW3']:fixed[r]=old[r]
for i,z in enumerate([1.0,-3.85,-8.7]):
 fixed['U'+str(95+i)]=(0,15.75,z,0)
 fixed['C'+str(91+2*i)]=(0,14.75,z+2.10,180)
 fixed['C'+str(92+2*i)]=(0,16.75,z+2.10,0)
fixed.update(C8=(0,42.985,-10.635,180),C601=(1,32.4,-11.6,180),C301=(1,24.4,-11.6,180),C17=(1,20.7,3.55,0),C18=(1,20.7,-4.95,0),C19=(1,20.7,4.65,0))
for r,v in fixed.items():move(r,*v);print(r,box(fs[r]))
print('zones',len(fs['U4'].Zones()))
import numpy as np
occ=np.zeros((2,421,1041),dtype=np.int16)
def block(h,l,u,v,w):
 occ[h,max(0,round((7-w)*20)):round((7-v)*20),max(0,round((l-6.5)*20)):round((u-6.5)*20)]=1
for h in range(2):
 block(h,36.7,59,-14,-12.2)
 for x in [6.5,56.5]:
  for z in [4,-10]:block(h,x-.3,x+1.8,z-.3,z+2.3)
for x in [26,36,46]:block(1,x-2.85,x+2.85,2.7,7)
block(0,37.75,39.25,2.35,3.85)
block(1,6.5,12.15,-8.6,4)
for r,(h,*_) in fixed.items():
 block(h,*(box(fs[r]) if r!='U4' else [18.15,37.85,-13.18,7]))
 for p in fs[r].Pads():
  if p.GetDrillSize().x:
   l,u,v,w=box(p);block(1-h,l-.24,u+.24,v-.24,w+.24)
block(0,13.8,18.16,-10.65,3.8)
def size(r):
 move(r,0,0,0,0);l,u,v,w=box(fs[r]);return (u-l)*(w-v)
targets={'U95':(13,-9),'U96':(15,-4),'U97':(15,1),'U151':(10,4),'U152':(13,4),'U153':(17,4),'U161':(10,-5),'U56':(51,1),'U81':(53,-5),'U601':(32,-9),'U301':(24,-9),'U109':(54,4),'U110':(55,0),'U111':(55,-5),'Q1':(52,-8),'Q2':(54,-9)}
for i in range(1,6):old['D'+str(i)]=(1,old['D'+str(i)][1],-2.25,old['D'+str(i)][3])
targets.update(U153=(10,-8),U161=(11,-4))
old.update(R32=(0,12,-4,90),R95=(0,12,-5,90),C161=(0,12,-3,90),R19=(0,20,-7,90),R20=(0,20,-8,90))
local={
 'C151':(9.25,5.95,180),'C152':(11.45,5.95,0),'C481':(13,3.3,90),
 'C153':(9.35,1.8,180),'C154':(13.45,1.5,90),'C482':(12.9,-1.9,0),
 'C155':(8,-7,90),'C156':(13,-7,90),'D481':(9.5,-10.65,0),
 'C161':(12.95,-3.3,90),'R32':(13,-5,90),'R95':(13,-6.8,90),
 'C109':(54,5.95,0),'C110':(55,2.4,0)}
for r,(x,z,a) in local.items():old[r]=(0,x,z,a)
targets.update(U151=(10.45,3.65),U152=(11.65,-.05),U161=(10.6,-4.25),U153=(10.45,-8.25))
placed=fixed.copy()
for r in sorted(set(parts)-set(fixed),key=lambda r:(0 if r in ['U1','U3','L1','U2'] else 1 if r.startswith(('U','Q')) else 1.5 if r in local else 2 if r in ['D1','D2','D3','D4','D5','C8','C9','C5'] else 3 if r.startswith('TP') else 4,-size(r),key(r))):
 h0,x0,z0,a0=old.get(r,(0,*targets.get(r,(16,-3) if page[r]>=7 else (48,-2)),0))
 links={p[2] for p in pins[r].values()}-{'GND','V33','NC'}
 near=[placed[j] for j in placed if links.intersection(v[2] for v in pins[j].values())]
 if near and r not in old and r not in targets:
  h0,x0,z0,_=near[-1]
 best=1e9
 for h in [h0,1-h0]:
  ii=occ[h].cumsum(0,dtype=np.int32).cumsum(1,dtype=np.int32)
  for a in [a0,a0+90]:
   move(r,h,0,0,a);l,u,v,w=box(fs[r]);dx=int(np.ceil((u-l-.001)*20));dy=int(np.ceil((w-v-.001)*20))
   m=ii[dy:,dx:]-ii[:-dy,dx:]-ii[dy:,:-dx]+ii[:-dy,:-dx]
   y,x=np.nonzero(m[7:402-dy,7:1022-dx]==0)
   if not len(x):continue
   X=(x+8)/20+6.5-l;Z=7-(y+8)/20-w
   score=(X-x0)**2+(Z-z0)**2+16*(h!=h0)+.16*(a!=a0)
   j=score.argmin()
   if score[j]<best:best=score[j];choice=h,round(X[j],3),round(Z[j],3),a
 assert best<1e9,r
 placed[r]=choice;move(r,*choice);block(choice[0],*box(fs[r]))
from permutation import arranger
slots={r:list(v) for r,v in placed.items()}
arranger(b,slots)
for r,v in slots.items():move(r,*v)
placed=slots
save('Implantation.csv' ,[['Repere','Dos','X','Z','Angle','Xmin','Xmax','Zmin','Zmax']]+[[r,*placed[r],*box(fs[r])] for r in sorted(fs,key=key)])
k.SaveBoard('KiCad/Cyclope.kicad_pcb',b)
