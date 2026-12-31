"""Planche de métrologie éphémère. Aucun perçage, aucune couche cuivre exportée."""
from surface import k,choice,lines,write,Path,re,compact,brand
from collections import Counter
import tempfile,subprocess
def key(a,b):
 return tuple(sorted((a,b)))
def gerber(path):
 counts=Counter()
 aperture={}
 cur=None
 for row in path.read_text().splitlines():
  if m:=re.fullmatch(r'%ADD(\d+)C,([.0-9]+)\*%',row):aperture[int(m[1])]=float(m[2])
  if m:=re.fullmatch(r'D(\d+)\*',row):cur=aperture[int(m[1])]
  if m:=re.fullmatch(r'X(-?\d+)Y(-?\d+)D0([12])\*',row):
   xy=(int(m[1]),-int(m[2]))
   if m[3]=='1':
    assert cur==.15
    counts[key(prev,xy)]+=1
   prev=xy
 return counts
def run(tmp,labels,mode):
 board=k.BOARD()
 data=[]
 for i,(name,cat,w,*_) in enumerate(labels):
  p=k.VECTOR2I_MM(20+20*(i%9),20+5*(i//9))
  if cat=='Produit':
   txt=k.PCB_TEXT(board);txt.SetText(name);board.Add(txt)
  else:
   fp=k.FOOTPRINT(board);fp.SetReference(name);fp.SetPosition(p)
   fp.Value().SetVisible(False)
   txt=fp.Reference();txt.SetVisible(True);board.Add(fp)
  txt.SetTextSize(k.VECTOR2I_MM(w,1));txt.SetTextThickness(150000)
  txt.SetPosition(p);txt.SetLayer(k.F_SilkS)
  data.append((name,w,p))
 file=tmp/'Gabarit.kicad_pcb'
 k.SaveBoard(str(file),board)
 # Comparaison de chaque segment projeté avec sa position en sortie KiCad.
 for face,mir in [('F.Silkscreen',False),('B.Silkscreen',True)]:
  if mir:
   for fp in board.GetFootprints():
    fp.Reference().SetLayer(k.B_SilkS);fp.Reference().SetMirrored(True)
   for txt in board.GetDrawings():
    txt.SetLayer(k.B_SilkS);txt.SetMirrored(True)
   k.SaveBoard(str(file),board)
  subprocess.run(['kicad-cli','pcb','export','gerbers','--no-protel-ext','--subtract-soldermask','-l',face,'-o',str(tmp)+'/',str(file)],check=True,capture_output=True)
  path,=tmp.glob('*-'+face[0]+'*.gbr')
  counts=gerber(path)
  expected=Counter()
  for name,w,p in data:
   for a,b in lines(name,w):
    def xy(pt):return (p.x+round(pt[0]*1e6)*(-1 if mir else 1),p.y+round(pt[1]*1e6))
    expected[key(xy(a),xy(b))]+=1
  # Le rendu de segments relatif à l’origine et le traceur absolu
  # peuvent différer par arrondi entier du nanomètre.
  assert sum(counts.values())==sum(expected.values())
  def flatten(seg):return sum(seg,())
  import itertools
  from collections import defaultdict
  buckets=defaultdict(list)
  for segment in counts:
   a,b=segment
   buckets[(a[0]//1000,a[1]//1000)].append(segment)
  peak=0
  for segment in expected.elements():
   x,y=segment[0]
   options=[item for dx,dy in itertools.product((-1,0,1),repeat=2)
            for item in buckets[(x//1000+dx,y//1000+dy)] if counts[item]]
   def error(item):return max(abs(c-d) for c,d in zip(flatten(item),flatten(segment)))
   assert options,(segment,face)
   nearest=min(options,key=error)
   peak=max(peak,error(nearest))
   assert peak<=5,(segment,nearest,peak)
   counts[nearest]-=1
  assert not any(counts.values())
  print(face,len(data),sum(expected.values()),peak)
  yield [mode,face,len(data),sum(expected.values()),peak]
short=[(t,'Repère',w) for r,t,c,w,*_ in compact]+[x for x in choice if x[0] in brand]
rows=[]
for mode,labels in [('initial',choice),('compact',short)]:
 with tempfile.TemporaryDirectory() as tmp:
  rows.extend(run(Path(tmp),labels,mode))
write('gerber','Noms Face Textes Segments Max_nm',rows)
