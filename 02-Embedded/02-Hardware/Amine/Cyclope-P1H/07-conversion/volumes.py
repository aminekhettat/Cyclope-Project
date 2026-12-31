"""Crée deux enveloppes VRML pour le contrôle mécanique sur copie de P1E."""
import pcbnew as k,sys,csv,re,math,shutil
from pathlib import Path
src=Path('../../Cyclope-P1E/Dossier')
root=Path(sys.argv[1]).resolve()
assert not root.exists()
shutil.copytree(src,root)
def box(x,y,z,w,h,d,color):
 coords=[]
 for i,j,l in [(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]:
  coords.append(' '.join(f'{v/2.54:.9f}' for v in [x+i*w/2,y+j*h/2,z+l*d/2]))
 return 'Shape { appearance Appearance { material Material { diffuseColor '+color+' } } geometry IndexedFaceSet { coord Coordinate { point [ '+', '.join(coords)+' ] } coordIndex [ 0,3,2,1,-1,4,5,6,7,-1,0,1,5,4,-1,1,2,6,5,-1,2,3,7,6,-1,3,0,4,7,-1 ] } }\n'
model=Path('Volumes');model.mkdir(exist_ok=True)
io=k.PCB_IO_KICAD_SEXPR()
board=k.LoadBoard(str(root/'P1A.kicad_pcb'))
lib=Path('Etude.pretty');lib.mkdir(exist_ok=True)
scene={t['Objet']:t for t in csv.DictReader(open('../01-faisabilite/Integration.csv'),delimiter=';')}
def add(f,filename):
 f.Models().clear()
 m=k.FP_3DMODEL()
 m.m_Filename='${KIPRJMOD}/Volumes/'+filename
 f.Models().push_back(m)
 assert len(f.Models())==1
for n,w,h,d in [('U3',2.1,3.1,1.),('L1',2.,1.6,1.)]:
 f=board.FindFootprintByReference(n)
 name=f.GetFPIDAsString().split(':')[1]
 file=name+'.wrl'
 text='#VRML V2.0 utf8\n# Cyclope P1H gabarit '+n+'\n'
 text+=box(0,0,d/2,w,h,d,'0.093 0.111 0.127' if n=='U3' else '0.281 0.295 0.314')
 if n=='U3':
  text+=box(-.65,1.05,.999,.26,.26,.002,'0.8 0.8 0.8')
  for i in range(1,11):
   p=next(p for p in f.Pads() if p.GetNumber()==str(i))
   dx=(p.GetPosition().x-f.GetPosition().x)/1e6;dy=(p.GetPosition().y-f.GetPosition().y)/1e6
   a,b=(-.9,.6) if i<=5 else ((.55,1.3) if i==8 else (.75,.9))
   assert (dx,dy,p.GetSize().x/1e6,p.GetSize().y/1e6)==(a,.5*(i-3 if i<=5 else 8-i),b,.25)
   if i==1:print("Rayon de coin cuivre mm",p.GetRoundRectCornerRadius()/1e6)
 (model/file).write_text(text)
 add(f,file)
 fp=k.FootprintLoad(str(root/'P1A.pretty'),name)
 add(fp,file)
 io.FootprintSave(str(lib.resolve()),fp)
 shutil.copy(lib/(name+'.kicad_mod'),root/'P1A.pretty')
 x=f.GetPosition().x/1e6-70;z=70-f.GetPosition().y/1e6
 sc=scene[n]
 x0,z0=[sum(float(sc[l+e]) for e in ('min','max'))/2 for l in ('X','Z')]
 print(n,'projection X Z, centre CAO, décalage X Z',*[round(j,3) for j in (x,z,x0,z0,x-x0,z-z0)])
 print(n,'jeu nominal vers diffuseur hors brasure',3.3-d+1)
shutil.copytree(model,root/'Volumes')
k.SaveBoard(str(root/'P1A.kicad_pcb'),board)
s=(src/'P1A.kicad_sym').read_text().split('(symbol "U3_1_1"')[1].split('(symbol "')[0]
pins=re.findall(r'\(pin (\w+) line.*?\(name "([^"]+)".*?\(number "(\d+)"',s)
assert [i[1] for i in pins]=='EN MODE AGND FB PG VOUT L2 GND L1 VIN'.split()
assert [i[2] for i in pins]==list(map(str,range(1,11)))
print('Broches vérifiées',pins)
