import os,csv,math,pcbnew as k,re
from pathlib import Path
from shapely import Polygon,union_all
lib=Path(os.environ.get('KICAD9_FOOTPRINT_DIR','/usr/share/kicad/footprints'))
def read(f):
 with open(f,encoding='utf-8-sig') as file:return list(csv.DictReader(file,delimiter=';'))
def save(f,data):
 with open(f,'w',encoding='utf-8-sig') as file:
  w=csv.DictWriter(file,data[0],delimiter=';');w.writeheader();w.writerows(data)
def xy(v):return (v.x/1e6,v.y/1e6)
def surface(f):
 p=f.GetCourtyard(f.GetLayer())
 poly=[]
 for i in range(p.OutlineCount()):
  c=p.Outline(i)
  poly.append(Polygon([xy(c.CPoint(j)) for j in range(c.PointCount())]))
 return union_all(poly)
from functools import lru_cache
@lru_cache
def charge(ref):
 libname,name=ref.split(':')
 fp=k.FootprintLoad(str(lib/(libname+'.pretty')),name)
 assert fp,ref
 return surface(fp).area
board=k.LoadBoard('../16-paire/KiCad/P1A.kicad_pcb')
contour=Polygon([(70+float(x['X_mm']),70-float(x['Z_mm'])) for x in read('../07-usb/contour.csv')])
assert contour.is_valid
catalog={x['Repère']:x for x in read('../../Cyclope-P1F/Documents-R3/05-Composants.csv')}
rows=[];before={'F.Cu':[],'B.Cu':[]};after={l:[] for l in before}
for f in board.GetFootprints():
 r=f.GetReference();l=f.GetLayerName();item=catalog[r]
 zone=surface(f).intersection(contour)
 before[l].append(zone)
 remove=item['Bloc'] in ['B2','B3','B5','B7'] and r not in ['J2','J3','D9','R23','R21','R22'] or r in ['C36','D5','R12','R13']
 if not remove:after[l].append(zone)
 rows.append(dict(lot='16',ref=r,face=l,MPN=item['Candidat'],code=item['Code catalogue'],mm2=round(zone.area,3),action='déposer pour étude' if remove else 'conserver pour étude',empreinte=f.GetFPIDAsString()))
assert len(rows)==len(catalog)
for lot,file in [('09','09-temperature/bom-Reference'),('11','11-camera/bom-Interne'),('12','12-interface/nomenclature'),('14V','14-commandes/Rappel/bom-Protege'),('17','17-entree/bom-Reservoir'),('18','18-integration/bom-Rappel')]:
 for x in read('../'+file+'.csv'):
  r=x['Repère']
  if r.startswith('J'):continue
  area=charge(x['Empreinte'])
  assert area>0,x
  rows.append(dict(lot=lot,ref=r,face='à placer',MPN=x['MPN'],code=x['LCSC'],mm2=round(area,3),action='ajout à étudier',empreinte=x['Empreinte']))
for x in read('../14-commandes/nomenclature.csv'):
 rows.append(dict(lot='14T',ref=x['Repère'],face='platine',MPN=x['MPN'],code=x['LCSC'],mm2='',action='carte séparée',empreinte=x['Empreinte']))
save('composants.csv',sorted(rows,key=lambda a:(a['lot'],a['ref'])))
s=contour.area*2
old=sum(union_all(v).area for v in before.values());keep=sum(union_all(v).area for v in after.values())
print('Surface des deux faces',s,'initial',old,'reste',keep)
add={}
for lot in ('09','11','12','14V','17','18'):
 add[lot]=sum(x['mm2'] for x in rows if x['lot']==lot)
print(add)
total=keep+sum(add.values())
print('surface cible',total,'taux',total/s,'taux initial',old/s,'supplément mm2 simple face pour même taux',s*(total/old-1))
print('absents',[(x['lot'],x['ref']) for x in rows if x['mm2']==0 or not re.fullmatch('C[0-9]+',x['code'])])
for a in {x['code'] for x in rows if x['code']}:
 mpns=set(x['MPN'] for x in rows if x['code']==a)
 if len(mpns)>1: print('ambigu',a,mpns)
print('taux après déport',(total-add['14V'])/s)
for r in rows:
 if r['lot']=='14V':r['face']='flanc'
sel=[r for r in rows if r['code'] and not r['action'].startswith('déposer')]
achats=[]
for code in sorted(set(r['code'] for r in sel)):
 groupe=[r for r in sel if r['code']==code]
 assert len(set(r['MPN'] for r in groupe))==1
 achats.append(dict(code=code,MPN=groupe[0]['MPN'],quantite=len(groupe),lot_repere=' '.join(r['lot']+'-'+r['ref'] for r in groupe),controle='Vérifier fiche, empreinte, stock, prix et lot avant commande'))
save('achats-etude.csv',achats)
print('pièces',len(sel),'codes',len(achats))
