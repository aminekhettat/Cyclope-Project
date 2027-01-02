from formes import *
results=[];summary=[];missing=[]
for r in read(src/'Profils.csv'):
 name=r['Copie']
 path=Path('../227-sda/Liaisons/Cyclope.kicad_pcb') if name=='H227' else (Path('../237-placements')/(name[-1]+'.kicad_pcb') if name.startswith('H237-') else src/name/'Cyclope.kicad_pcb')
 assert digest(path)==r['SHA256']
 b=k.LoadBoard(str(path))
 pairs,vias=inspect(name,b)
 root=src/'test-reports'/name
 for profile in ('JLCPCB','PCBWay'):
  rule=Path.home()/'.local/share/kicad/9.0/Druid-1.2.0'/profile/(profile+'.kicad_dru')
  cfg,=[x for x in read(root/'Profils.csv') if x['Profil']==profile]
  assert digest(rule)==cfg['SHA256_DRU']
  v=json.loads((root/(profile+'.json')).read_text())['violations']
  marks={tuple(sorted(o['uuid'] for o in row['items'])) for row in v if row['type']=='silk_overlap'}
  assert len(marks)==199
  for key in marks:
   if key not in pairs or pairs[key][5]>=.15:missing.append((name,profile,*key,pairs.get(key,['']*6)[5]))
  reported=Counter(a['type'] for a in v)
  ann={u for u,d in vias.items() if d<(450000 if profile=='JLCPCB' else 500000)}
  diameter={u for u,d in vias.items() if d<450000 and profile=='JLCPCB'}
  for typ,expected in [('annular_width',ann),('via_diameter',diameter)]:
   subset={a['items'][0]['uuid'] for a in v if a['type']==typ}
   assert subset<=expected and len(subset)==min(199,len(expected))
  distinct=[x for x in pairs.values() if x[5]<.1497]
  safe=sum(key not in marks and x[5]<.1497 for key,x in pairs.items())
  extra=safe+len(ann)-reported['annular_width']+len(diameter)-reported['via_diameter']
  summary.append([name,profile,len(v),len(ann),len(diameter),len(distinct),sum(x[2]=='Dessin' for x in distinct),len(pairs)-len(distinct),safe,extra,len(v)+extra])
  for key,x in sorted(pairs.items()):results.append([*x,profile,int(key in marks)])
save('Mesures','Carte Face Nature Repere Pad Jeu_mm UUID_encre UUID_pad Profil Signale',results)
save('Synthese','Carte Profil DRC Anneaux Diametres Paires_net Dessins Proches_seuil Paires_hors_rapport Supplement Cumul_indicatif',summary)
print('Non recoupes',len(missing),missing[:2])
assert not missing
