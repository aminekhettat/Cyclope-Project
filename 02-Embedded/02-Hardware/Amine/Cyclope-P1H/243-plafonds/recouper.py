"""Croisement avec l'analyse des textes H238 et avec les jeux KiCad."""
import csv,json,re
from pathlib import Path
src=Path('../238-druid')
def read(p):
 with open(str(p)+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split())
  for l in r:
   assert len(l)==len(h.split())
   w.writerow(l)
allpairs=read('Mesures')
errors=[];groups=[];delta=[];perref=[]
for r in read('Synthese'):
 name,profile=r['Carte'],r['Profil']
 pairs={tuple(sorted([v['UUID_encre'],v['UUID_pad']])):v for v in allpairs if v['Carte']==name and v['Profil']==profile}
 assert len(pairs)==int(r['Paires_net']) and int(r['Proches_seuil'])==0
 if name=='H227':baseline=pairs
 for key in sorted(set(baseline)^set(pairs)):
  v=pairs[key] if key in pairs else baseline[key]
  delta.append([name,profile,'Ajout' if key in pairs else 'Retrait',v['Nature'],v['Repere'],v['Pad'],v['Jeu_mm']])
 report=json.loads((src/'test-reports'/name/(profile+'.json')).read_text())
 for v in report['violations']:
  if v['type']!='silk_overlap':continue
  key=tuple(sorted(o['uuid'] for o in v['items']))
  d=float(re.search(r'réel ([0-9.]+) mm',v['description'])[1])
  errors.append(abs(d-float(pairs[key]['Jeu_mm'])))
  if pairs[key]["Nature"]=="Dessin":assert errors[-1]<.0003
  assert d<.15 and float(pairs[key]["Jeu_mm"])<.1497
 observed={v['Repere'] for v in pairs.values() if v['Nature']=='Texte'}
 expected={v['Ref'] for v in read(src/'Masque') if v['Carte']==name and float(v['Jeu_mm'])<.15}
 assert observed==expected
 for nature in ('Texte','Dessin'):
  q=[v for v in pairs.values() if v['Nature']==nature]
  ids={v['UUID_encre'] for v in q}
  refs=sorted({v['Repere'] for v in q})
  near=min(q,key=lambda v:float(v['Jeu_mm']))
  groups.append([name,profile,nature,len(q),len(ids),len(refs),sum(v['Signale']=='1' for v in q),sum(v['Repere']==v['Pad'].split('.')[0] for v in q),near['Repere'],near['Pad'],near['Jeu_mm']])
  if profile=='JLCPCB':
   for ref in refs:
    items=[v for v in q if v['Repere']==ref]
    perref.append([name,nature,ref,len(items),len({v['UUID_encre'] for v in items}),min(float(v['Jeu_mm']) for v in items),','.join(sorted({v['Pad'] for v in items}))])
print('KiCad',len(errors),'écart maximal',max(errors))
assert len(errors)==16*199
traits=read("Traits")
assert len(traits)==sum(r["Nature"]=="Texte" for r in allpairs)
assert all(float(t["Ecart_poly_mm"])<.0003 and float(t["Min_mm"])<.15 for t in traits)
q=[t for t in traits if t["KiCad_mm"]]
print(len(q),sum(float(t["Ecart_trait_mm"])>.0003 for t in q),sum(abs(float(t["KiCad_mm"])-float(t["Min_mm"]))>.0003 for t in q))
print("cas",sorted({(t["Ref"],t["Pad"]) for t in q if float(t["Ecart_trait_mm"])>.0003})[:12])
save('Groupes','Carte Profil Nature Paires Objets Reperes Signales Meme_repere Pire_repere Pire_pad Minimum_mm',groups)
save('Ecarts','Carte Profil Variation Nature Repere Pad Jeu_mm',delta)
save('ParRepere','Carte Nature Repere Paires Objets Minimum_mm Pads',perref)
