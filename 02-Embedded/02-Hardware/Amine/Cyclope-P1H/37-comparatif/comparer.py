"""Comparer les projections figées et vérifier la cohérence avec les témoins."""
import csv,hashlib
from pathlib import Path
from collections import Counter
import pcbnew as k
sources={}
def read(path):
 p=Path(path+'.csv')
 sources[str(p)]=hashlib.sha256(p.read_bytes()).hexdigest()
 with p.open(encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
def write(path,h,rows):
 with open(path+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(rows)
codes={r['code']:r for path in ('19-monocarte','24-front','27-logique','30-arret','28-budget','32-preavis','35-pack') for r in read('../'+path+'/catalogue')}
base=read('../28-budget/nomenclature')
t3=read('../32-preavis/T3/occupation')
bq=read('../35-pack/BQ/occupation')
parts=read('../35-pack/projection')
fp=k.FootprintLoad('/usr/share/kicad/footprints/Connector_JST.pretty','JST_ACH_BM03B-ACHSS-GAN-ETF_1x03-1MP_P1.20mm_Vertical')
box=fp.GetBoundingBox(False,False)
ach=box.GetWidth()*box.GetHeight()/1e12
report=[];details=[];lists={}
for a in ['P1E','Ac','B']:
 initial={r['repère']:r for r in base if r['variante']==('P1E' if a=='P1E' else a+'-mixte')}
 area={k:float(v['mm2']) for k,v in initial.items()}
 if a=='P1E':
  bom={k:r['code'] for k,r in initial.items()}
 else:
  bom={r['ref']:r['code'] for r in parts if r['base']==a}
  area.update({r['ref']:float(r['encombrement_mm2']) for r in t3})
  area['J3']=ach
  if a=='B':
   del area['R93']
   area.update({r['ref']:float(r['encombrement_mm2']) for r in bq})
  assert set(bom)==set(area)
  assert all(r['MPN']==codes[r['code']]['attendu'] for r in parts if r['base']==a)
 assert len(bom)==dict(P1E=84,Ac=118,B=117)[a]
 assert all(codes[c]['etat']=='InStock' and codes[c]['lu']==codes[c]['attendu'] for c in bom.values())
 lists[a]=bom
 for ref,c in sorted(bom.items()):
  details.append([a,ref,c,codes[c]['lu'],round(area[ref],4),codes[c]['min_USD'],codes[c]['max_USD'],codes[c]['source']])
 def stats(group,items):
  report.append([a,group,len(items),len(set(items.values())),round(sum(area[r] for r in items),2),*[round(sum(float(codes[c][key]) for c in items.values()),4) for key in ['min_USD','max_USD']]])
 stats('total',bom)
 if a=='B':
  for name in ['Ac','B']:
   diff={r:c for r,c in lists[name].items() if lists['Ac' if name=='B' else 'B'].get(r)!=c}
   print(name,'écarts',len(diff),' '.join(diff))
write('pieces','variante repere code MPN rectangle_mm2 min_USD max_USD catalogue',details)
write('ensemble','variante groupe poses codes rectangles_mm2 min_USD max_USD',report)
print(report)
write('ecarts','repere P1E Ac B',[[r,*[lists[a].get(r,'') for a in lists]] for r in sorted(set.union(*(set(v) for v in lists.values()))) if len({v.get(r) for v in lists.values()})>1])
cases=read('../36-autonomie/comparatif')
st=[]
for arch in 'RAB':
 for p in ['nu','court','plan']:
  for air in ['25','35']:
   for q in ['0.6','0.8','1.0']:
    for peak in ['500','858']:
     x=[r for r in cases if [r[k] for k in ['arch','plaque','air','soc_depart','pic_mA']]==[arch,p,air,q,peak]]
     assert len(x)==5
     st.append([arch,p,air,q,peak,*[sum(int(r[k]) for r in x) for k in ['n','SYS3200','nominal','strict']],*[max(float(r[k]) for r in x) for k in ['max_peau','max_local','max_cellule']]])
write('usage','arch plaque air soc pic_mA n SYS3200 nominal strict max_peau max_local max_cellule',st)
jpeg=read('../../Cyclope-P1G/106-jpeg/comparaison')
tx=read('../../Cyclope-P1G/106-jpeg/flux106')
assert len(jpeg)==27 and len(tx)==324
for r in tx:
 n=int(jpeg[int(r['image'])]['temoin' if r['choix']=='0' else 'sortie'])
 assert abs((n+384)*8/float(r['debit'])-float(r['radio']))<1e-6
budget=read('../36-autonomie/budget')
out=[]
for r in budget:
 if r['cellule_mOhm']!='400' or r['faisceau_mOhm']!='70' or r['soc_entree']!='0.8':continue
 t=float(r['borne_ms'])
 for mb in [2,10,20,40]:
  n=int(t*mb*125)-384 if t>=.1 else 0
  ok=sum(int(j['sortie'])<=n for j in jpeg)
  out.append([*[r[k] for k in 'arch plaque air ips capture_ms repos_mA limite_C borne_ms contrainte'.split()],mb,max(0,n),ok])
write('flux','arch plaque air ips capture_ms repos_mA limite_C borne_ms contrainte Mbit_s octets_max compatibles_sur_27',out)
write('sources','fichier sha256',sorted(sources.items()))
