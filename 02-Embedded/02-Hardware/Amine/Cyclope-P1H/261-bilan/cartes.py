"""Relecture des rapports natifs sur les onze cartes et du témoin historique."""
from pathlib import Path
import csv,re,json,hashlib,collections
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def save(p,h,rows):
 with open(p+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(rows)
paths={int(p.name.split('-')[0]):p for p in Path('..').glob('2[0-9][0-9]-*') if p.is_dir()}
items=[('H155',Path('../155-serigraphie/KiCad/Cyclope.kicad_pcb'),155,None),('H227',paths[227]/'Liaisons/Cyclope.kicad_pcb',237,'H227')]
for rev,names in [(237,'ABCD'),(238,'ABC'),(245,['V1','V2'])]:
 for n in names:items.append((f'H{rev}-{n}',paths[rev]/(n+'.kicad_pcb' if rev==237 else n+'/Cyclope.kicad_pcb'),rev,n))
items.append(("H244",paths[244]/"Contours/Cyclope.kicad_pcb",244,"Contours"))
by={};table=[];reports=[]
for name,pcb,rev,k in items:
 src=pcb.read_bytes();sha=hashlib.sha256(src).hexdigest();s=src.decode()
 nets=dict(re.findall(r'^\t\(net (\d+) "([^"]+)"\)',s,re.M))
 via=collections.Counter()
 for block in s.split('\n\t(via\n')[1:]:
  b=block.split('\n\t)',1)[0]
  via[nets[re.search(r'\(net (\d+)\)',b)[1]]]+=1
 assert sum(via.values())==(319 if rev==155 else 318)
 assert s.count('\n\t(footprint "')==166
 by[name]=via
 if rev==155:
  path=Path('../156-distribution')
  erc=path/'H155-erc.json';drc=[('Projet',path/'H155-reference.json')]
  copper=loops=['']*4
 else:
  label=name if k!='H227' and rev==237 else k
  path=paths[245 if rev==245 else 238]/'test-reports'/label
  erc=paths[227]/'erc.json' if k=='H227' else paths[rev]/'test-reports'/k/'erc.json'
  if rev==244:path=paths[244]/"test-reports/Contours";erc=path/"ERC.json"
  profile=read(path/'Profils.csv')
  assert [r['Profil'] for r in profile]==['Projet','JLCPCB','PCBWay']
  assert all(r['SHA256_PCB']==sha for r in profile)
  drc=[(r['Profil'],path/(r['Profil']+'.json')) for r in profile]
  if rev==244:rev,k=237,'H227'
  ref='V1' if k=='V2' else k
  loops,=[r for r in read(paths[rev]/'Boucles.csv') if r['Carte']==ref]
  copper,=[r for r in read(paths[rev]/'Comparaison.csv') if r['Carte']==ref and r['Fab']=='J']
  loops=[loops[l+'_nH'] for l in ['Entree','Sortie','Coeur','L1']]
  copper=[copper[l] for l in ['Cuivre_mW','LX_mOhm','VSYS_mV','WROOM_mV']]
 sheets=json.loads(erc.read_text())['sheets']
 assert sheets
 count=sum(len(r['violations']) for r in sheets)
 stats={}
 for i,(category,p) in enumerate(drc):
  d=json.loads(p.read_text())
  assert set(['error','warning'])<=set(d['included_severities'])
  z=[len(d[t]) for t in ('violations','unconnected_items','schematic_parity')]
  stats[category]=z[0]
  if rev!=155:assert z==[int(profile[i][field]) for field in ('Violations','Ouverts','Parite')]
  assert count==z[1]==z[2]==0
  reports.append([name,category,str(p),str(erc),sha,hashlib.sha256(p.read_bytes()).hexdigest(),*z,count])
 table.append([name,sum(via.values()),stats['Projet'],stats.get('JLCPCB',''),stats.get('PCBWay',''),count,z[1],z[2],*loops,*copper])
assert len(reports)==34
save('Cartes','Carte Vias Projet JLCPCB PCBWay ERC Ouverts Parite Entree_nH Sortie_nH Coeur_nH L1_nH Cuivre_mW LX_mOhm VSYS_mV WROOM_mV',table)
save('Rapports','Carte Profil Rapport ERC SHA256_PCB SHA256_rapport Violations Ouverts Parite ERC_total',reports)
data=[]
for n in sorted(set().union(*by.values())):
 a,b=by['H155'][n],by['H227'][n]
 data.append([n,*[v[n] for v in by.values()],a-b,round(100*(a-b)/a,5) if a else ''])
assert [r[0] for r in data if r[-2]]==['USB_DP']
data.append(['Total',*[sum(x.values()) for x in by.values()],1,round(100/319,5)])
save('Vias','Net '+' '.join(by)+' Gain_H155_H227 Gain_pct',data)
print(len(reports),len(data),table[-1])
