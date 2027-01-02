from formes import *
import re
rows=[]
for r in read(src/'Profils.csv'):
 name=r['Copie']
 path=Path('../227-sda/Liaisons/Cyclope.kicad_pcb') if name=='H227' else (Path('../237-placements')/(name[-1]+'.kicad_pcb') if name.startswith('H237-') else src/name/'Cyclope.kicad_pcb')
 assert digest(path)==r['SHA256']
 b=k.LoadBoard(str(path))
 items={uid(t):t for f in b.GetFootprints() for t in (f.Reference(),*f.Pads())}
 items.update({uid(t):t for t in b.GetDrawings() if t.GetClass()=='PCB_TEXT'})
 data=[a for a in read('Mesures.csv') if a['Carte']==name and a['Nature']=='Texte']
 checks={}
 for profile in ('JLCPCB','PCBWay'):
  for v in json.loads((src/'test-reports'/name/(profile+'.json')).read_text())['violations']:
   if v['type']=='silk_overlap':
    key=tuple(sorted(t['uuid'] for t in v['items']))
    checks[(profile,*key)]=float(re.search(r'réel ([0-9.]+) mm',v['description'])[1])
 for a in data:
  id1,id2=a['UUID_encre'],a['UUID_pad']
  t=items[id1];pad=items[id2]
  z=geom(pad,k.F_Mask if t.GetLayer()==k.F_SilkS else k.B_Mask)
  s=t.GetEffectiveTextShape().Format()
  ds=[]
  for seg in s.split('SHAPE_SEGMENT')[1:]:
   x,y,u,v,w=[int(x)/1e6 for x in re.findall(r'-?\d{4,}',seg)]
   assert w==.12
   ds.append(max(0,sh.LineString([(x,y),(u,v)]).distance(z)-w/2))
  d=checks.get((a['Profil'],*sorted([id1,id2])))
  m=min(ds);err=abs(m-float(a['Jeu_mm']))
  best=min(ds,key=lambda x:abs(x-d)) if d is not None else None
  rows.append([name,a['Profil'],a['Repere'],a['Pad'],len(ds),m,err,d,best,abs(best-d) if best is not None else None])
print('minimum',max(r[6] for r in rows),'trait',max(r[9] or 0 for r in rows))
print('exemples',sorted(rows,key=lambda x:x[9] or 0)[-2:])
save('Traits','Carte Profil Ref Pad Traits Min_mm Ecart_poly_mm KiCad_mm Proche_mm Ecart_trait_mm',rows)
