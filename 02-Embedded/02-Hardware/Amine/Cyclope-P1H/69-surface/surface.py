"""Étude en lecture seule. KiCad 9 et Shapely 2."""
import csv,re,math
from pathlib import Path
from functools import lru_cache
import pcbnew as k
from shapely.geometry import MultiLineString
from shapely.ops import unary_union
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.reader(f,delimiter=';'))[1:]
def write(p,h,rows):
 with open(p+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n')
  w.writerow(h.split());w.writerows(rows)
source=read('../68-isolement-usb/reperes.csv')
brand=[s for s,t,_ in read('../58-marquage/marquage.csv') if t=='Produit']
assert len(source)==153 and len(brand)==3
p=Path('../../Cyclope-P1E/Dossier')
b=k.LoadBoard(str(p/'P1A.kicad_pcb'))
fps={f.GetReference():f for f in b.GetFootprints()}
def dims(f):
 box=f.GetBoundingBox(False,False)
 return box.GetWidth()/1e6,box.GetHeight()/1e6
def lib(folder,pat):
 path,=Path('/usr/share/kicad/footprints/'+folder+'.pretty').glob(pat+'.kicad_mod')
 f=k.FootprintLoad(str(path.parent),path.stem)
 return (*dims(f),path.stem)
stock={}
for r,v,fp,mpn,c,*_ in read(p/'Catalogue.csv'):
 if r in fps:stock[c]=(*dims(fps[r]),'P1E '+r)
for file in sorted(Path('..').glob('**/occupation.csv')):
 if not re.match(r'^[0-6][0-9]-',file.parts[1]) or int(file.parts[1][:2])>68:continue
 for row in read(file):
  if len(row)!=9 or not re.fullmatch('C[0-9]+',row[1]):continue
  r,c,x,y,l,t,h,d,area=row
  if c in stock and stock[c][2].startswith('P1E'):continue
  stock[c]=(float(h)-float(l),float(d)-float(t),str(file.parent)+' '+r)
stock['C5118705']=lib('Connector_JST','JST_ACH_BM03B*')
stock['C12512']=lib('Package_TO_SOT_SMD','SOT-353_SC-70-5')
stock['C552764']=(1.6,1.6,'Réserve DFN1010B-6, empreinte à confirmer')
pads=[list(map(float,row[3:7])) for row in read('../19-monocarte/pastilles.csv') if row[0]=='U4']
stock['C2913202']=(max(a[1] for a in pads)-min(a[0] for a in pads),7-min(a[2] for a in pads),'H19 projection sous module')
areas=[]
for r,cat,c in source:
 if r.startswith('TP'):w,h,s=1,1,'Pastille seule Ø1'
 elif r=='R33':w,h,s=(*dims(fps[r]),'P1E R33')
 elif r=='C57':w,h,s=stock['C113780']
 else:w,h,s=stock[c]
 assert w>0 and h>0
 areas.append([r,cat,c,round(w,4),round(h,4),round(w*h,4),s])
write('empreintes','Repère Classe Code X_mm Y_mm Réserve_mm2 Source',areas)
@lru_cache(None)
def lines(s,width):
 t=k.PCB_TEXT(b);t.SetText(s)
 t.SetTextSize(k.VECTOR2I_MM(width,1))
 t.SetTextThickness(150000)
 shape=t.GetEffectiveTextShape()
 data=re.findall(r'SHAPE_SEGMENT\( VECTOR2I\( *(-?\d+), *(-?\d+)\), VECTOR2I\( *(-?\d+), *(-?\d+)\), 150000\)',shape.Format())
 assert len(data)==shape.Size(),(s,len(data),shape.Size())
 return [((int(x)/1e6,int(y)/1e6),(int(X)/1e6,int(Y)/1e6)) for x,y,X,Y in data]
def label(s,width):
 strokes=lines(s,width)
 parts=[]
 for char in s:
  if char==' ':continue
  n=len(lines(char,width))
  parts.append(MultiLineString(strokes[:n]))
  strokes=strokes[n:]
 assert not strokes
 gap=min(a.distance(b)-.15 for a,b in zip(parts,parts[1:]))
 x,y,X,Y=unary_union(parts).bounds
 return X-x+.15,Y-y+.15,gap
texts=[]
for w in (1.10,1.075,1.05,1,.95,.9,.875,.85,.8,.75,.7):
 for r,cat,c in source+[(r,'Produit','') for r in brand]:
  x,y,g=label(r,w)
  texts.append([r,cat,w,round(x,6),round(y,6),round(g,6),round((x+.15)*(y+.15),5),int(g>=.15-1e-6)])
write('textes','Repère Classe Largeur_police_mm X_encre_mm Y_encre_mm Jeu_mm Réserve_mm2 Conforme_jeu',texts)
total=sum(x[5] for x in areas)
print('empreintes',total)
for w in sorted(set(t[2] for t in texts),reverse=True):
 group=[t for t in texts if t[2]==w]
 print(w,round(sum(t[6] for t in group),2),sum(t[-1] for t in group),min(t[5] for t in group))
def select(r):
 return min((t for t in texts if t[0]==r and t[5]>=.155),key=lambda t:t[2])
choice=[select(r) for r,_,_ in source]+[select(r) for r in brand]
write('largeurs','Repère Classe Largeur_police_mm X_encre_mm Y_encre_mm Jeu_mm Réserve_mm2 Conforme_jeu',choice)
assert len(choice)==156 and len(set(t[0] for t in choice))==156
# Enveloppe très optimiste. Aucune réserve entre les cellules de texte et leurs voisines.
variants=[]
for title,group in [('H60',set('R681 R682 R683 R684 C681 U681 TP31'.split())),('H68',set())]:
 labels=[t for t in choice if t[0] not in group]
 parts=[t for t in areas if t[0] not in group]
 for delta in (0,1.45):
  gross=2*(42*19+18*delta)
  for margin in (0,.15):
   legend=sum((t[3]+margin)*(t[4]+margin) for t in labels)
   body=sum(t[5] for t in parts)
   variants.append([title,len(parts),delta,margin,*map(lambda x:round(x,3),(gross,body,legend,gross-body-legend))])
write('bilan','Périmètre Repères Extension_mm Jeu_texte_mm Brut_mm2 Empreintes_mm2 Textes_mm2 Solde_mm2',variants)
# Proposition de correspondance uniquement. Conserver les repères à un ou deux chiffres.
used={r for r,_,_ in source}
compact=[]
for r,cat,c in source:
 prefix,digits=re.fullmatch(r'([A-Z]+)([0-9]+)',r).groups()
 target=r
 if len(digits)>2:
  target=next(prefix+str(i) for i in range(1,100) if prefix+str(i) not in used)
  used.add(target)
 if target==r:row=select(r)
 else:
  for w in (.7,.75,.8,.85,.875,.9,.95,1,1.05,1.075,1.1):
   x,y,g=label(target,w)
   if g>=.155:break
  assert g>=.155
  row=[target,cat,w,x,y,g,(x+.15)*(y+.15),1]
 compact.append([r,target,c,row[2],round(row[5],6),row[6]])
assert len(set(x[1] for x in compact))==153
assert all(r==t for r,t,*_ in compact if r.startswith('TP'))
write('correspondance','Actuel Proposition Code Largeur_police_mm Jeu_mm Réserve_mm2',compact)
from shapely.geometry import box
from shapely.ops import unary_union
region=box(9,-12,51,7).union(box(19,-13.45,37,-12))
def rect(r):
 z=fps[r].GetBoundingBox(False,False)
 return box(z.GetLeft()/1e6-70,70-z.GetBottom()/1e6,z.GetRight()/1e6-70,70-z.GetTop()/1e6)
# Inclure l’interdiction sous antenne sur les deux faces sans recompter U4.
keep=box(19,6.75,37,13.25).intersection(region)
fixed=['U4','J1','J2','SW1','SW2','SW3','D9']
front=unary_union([keep,box(min(a[0] for a in pads),min(a[2] for a in pads),max(a[1] for a in pads),7).intersection(region),rect("D9").intersection(region)])
back=unary_union([keep]+[rect(r).intersection(region) for r in fixed[1:] if fps[r].GetLayer()==k.B_Cu])
assert all(fps[r].GetLayer()==k.B_Cu for r in fixed[1:-1]) and fps["D9"].GetLayer()==k.F_Cu
assert all(next(c for t,cat,c in source if t==r)==next(x[4] for x in read(p/'Catalogue.csv') if x[0]==r) for r in fixed)
budget=[]
for version,omit in [('H60',set('R681 R682 R683 R684 C681 U681 TP31'.split())),('H68',set())]:
 body=front.area+back.area+sum(x[5] for x in areas if x[0] not in fixed and x[0] not in omit)
 for mode in ['initial','compact']:
  reserve=sum(t[6] for t in choice if t[1]=='Produit')
  reserve+=sum(t[-1] for t in compact if t[0] not in omit) if mode=='compact' else sum(t[6] for t in choice if t[1]!='Produit' and t[0] not in omit)
  budget.append([version,mode,*[round(x,3) for x in (region.area*2,front.area,back.area,body,reserve,region.area*2-body-reserve)]])
write('contour','Hypothèse Noms Brut_mm2 Fixes_avant_mm2 Fixes_arrière_mm2 Empreintes_mm2 Marquage_mm2 Solde_mm2',budget)
