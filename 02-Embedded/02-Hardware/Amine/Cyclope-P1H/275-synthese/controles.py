"""Relecture KiCad et recoupement des archives existantes, sans lancer de nouveau DRC."""
from pathlib import Path
src=Path('../261-bilan/cartes.py').read_text()
exec(src[:src.index('by={}')])
items.append(('H263',paths[263]/'Mesure/Cyclope.kicad_pcb',263,'Mesure'))
byname={n:p for n,p,_,_ in items}
historique=read('../261-bilan/Rapports.csv')
assert len(historique)==34
for k in ('Projet','JLCPCB','PCBWay'):
 folder=paths[263]/'test-reports'
 historique.append(dict(Carte='H263',Profil=k,Rapport=folder/(k+'.json'),ERC=folder/'ERC.json'))
out=[];types=[];checks=[]
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
for n,pcb in byname.items():
 s=pcb.read_text()
 assert s.count('\n\t(footprint "')==166
 vias=s.count('\n\t(via\n')
 assert vias==(319 if n=='H155' else 318)
 sh=digest(pcb)
 for r in historique:
  if r['Carte']!=n:continue
  profile=r['Profil'];d=json.loads(Path(r['Rapport']).read_text());e=json.loads(Path(r['ERC']).read_text())
  for j in (d,e):assert {'warning','error'}<=set(j['included_severities'])
  z=[len(d[t]) for t in ('violations','unconnected_items','schematic_parity')]
  assert e['sheets']
  z.append(sum(len(x['violations']) for x in e['sheets']))
  if n!='H263':
   assert r['SHA256_PCB']==sh and r['SHA256_rapport']==digest(r['Rapport'])
   assert z==[int(r[t]) for t in ('Violations','Ouverts','Parite','ERC_total')]
  else:
   def values(x):return re.sub(r'\(property "Value" "(?:34k8|10k) 0.1%"',r'(property "Value" "10k"',x)
   assert values(s)==values(byname['H227'].read_text())
  c=collections.Counter((i['severity'],i['type']) for i in d['violations'])
  assert sum(c.values())==z[0]
  types.extend([n,profile,*k,v] for k,v in sorted(c.items()))
  out.append([n,profile,vias,*z,sum(v for (severity,t),v in c.items() if severity=='error'),int(not any(z))])
  checks.append([n,profile,pcb,sh,r['Rapport'],digest(r['Rapport']),r['ERC'],digest(r['ERC'])])
assert len(byname)==13 and len(out)==37
save('Controles','Carte Profil Vias Violations Ouverts Parite ERC Erreurs_DRC Sans_ecart',out)
save('Familles','Carte Profil Severite Type Nombre',types)
save('Empreintes','Carte Profil PCB SHA256_PCB DRC SHA256_DRC ERC SHA256_ERC',checks)
print(len(out),sum(x[-1] for x in out))
