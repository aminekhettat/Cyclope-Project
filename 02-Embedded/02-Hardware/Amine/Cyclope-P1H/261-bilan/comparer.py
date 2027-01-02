"""Rejeu identique sur chaque géométrie à partir du solveur de charge H232."""
from pathlib import Path
import sys,csv,hashlib,math
from functools import lru_cache
import numpy as np
root=Path('../232-courant')
sys.path.insert(0,str(root.resolve()))
import charges as h
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def save(p,head,data):
 assert all(len(r)==len(head.split()) for r in data)
 with open(p+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(head.split());w.writerows(data)
origins={'H155':Path('.'),'H237':Path('../237-placements'),'H238':Path('../238-druid'),'H245':Path('../245-cem')}
folders={};baseline=None
for rev,folder in origins.items():
 c=read(folder/'Cuivres.csv')
 m={(r['Carte'],r['Net']):r['Empreinte'] for r in c}
 orig={r['Net']:r['Empreinte'] for r in c if r['Carte']=='H227'}
 if baseline is None:baseline=orig
 assert baseline==orig and len(orig)==17
 for r in c:
  assert r['Empreinte']==m[r['Source'],r['Net']]
  name=r['Carte'] if r['Carte'] in ('H227','H155') else rev+'-'+r['Carte']
  folders.setdefault(name,{})[r['Net']]=root if r['Source']=='H227' else folder/'test-reports'/r['Source']
folders['H245-V2']=folders['H245-V1'];folders['H244']=folders['H227']
@lru_cache(None)
def extract(path):
 t=read(path)
 assert max(abs(float(a['Residuel_A'])) for a in t)<1e-7
 z=np.array([[float(a[b['Port']]) for b in t] for a in t])
 assert np.allclose(z,z.T,atol=1e-6) and np.linalg.eigvalsh(z).min()>-1e-6
 return {a['Port']:{b['Port']:float(a[b['Port']])*.001 for b in t} for a in t}
def mat(fab,n):
 return extract(folders[name][n]/(h.source(fab,n)+'-Z.csv'))
h.matrix=mat
limits=[];totals=[];power=[];ref={};rows=[];phases=[];sources=[]
names=[r['Carte'] for r in read('Cartes.csv')]
assert set(names)==set(folders)
if '--copies' in sys.argv:names.remove('H155')
for name in names:
 for fab in ['J','P']:
  for n in folders[name]:
   p=folders[name][n]/(h.source(fab,n)+'-Z.csv')
   sources.append([name,fab,n,str(p),hashlib.sha256(p.read_bytes()).hexdigest()])
  fails=0;worst={};nb=0
  for key,seq in h.scenarios(fab):
   _,coin,temp,voc,cell,profile,port=key
   for j,(d,c,v,m,f) in enumerate(seq):
    nb+=1
    fails+=bool(f)
    limits.append([name,*key,j,d,*[m.get(n) for n in 'BAT USB VIN SYS ALDO WROOM IO AV DV'.split()],f or 'OK'])
    if coin=='Chaud' and profile=='Capture_TX':
     loss=sum(i*v[n,q] for n,a in c.items() for q,i in a.items())
     phases.append([name,fab,j,d,loss,c['BAT']['pack'],v['BAT','pack']+v['GND','pack'],v['VSYS','buck']+v['GND','buck'],v['V33','radio']+v['GND','radio'],*[round(m[x]*1000,7) if x in m else '' for x in ('IO','AV','DV','WROOM','SYS')]])
     if name=='H227':
      assert abs(loss-float(next(r['P_reseaux_mW'] for r in read('../245-cem/Phases.csv') if r['Carte']==name and r['Fab']==fab and int(r['Phase'])==j)))<1e-5
   if coin=='Chaud' and profile=='Capture_TX':
    for n,p in h.routes:
     z=mat(fab,n)[p][p]*1196.5
     if n.startswith('LX'):
      # Rejeu du démarrage témoin à courant identique, hors cycle de capture.
      t,=[r for r in read('Bobine.csv') if r['Debut_us']=='300' and r['Fin_us']=='550']
      rms=float(t['Eff_A']);pic=float(t['Pic_signe_A']);drop=z*pic;label='Direct_300_550us'
     else:
      rms=h.moment([(d,c[n][p]) for d,c,*_ in seq])[1]
      pic=max(abs(c[n][p]) for d,c,*_ in seq)
      drop=max(abs(v[n,p]) for _,_,v,_,_ in seq);label='Capture_TX_200ms'
     rows.append([name,fab,n,p,label,z,rms,pic,drop,z*rms*rms])
  assert nb==85
  totals.append([name,fab,nb,fails])
for fab in ['J','P']:
 check=read(root/('Marges-'+fab+'.csv'))
 actual=[r for r in limits if r[0]=='H227' and r[1]==fab]
 for a,b in zip(actual,check,strict=True):
  assert a[-1]==b['Echecs'] and a[2]==b['Coin'] and a[6]==b['Profil'] and a[8]==int(b['Phase'])
  for v,k in zip(a[10:-1],'BAT USB VIN SYS ALDO WROOM IO AV DV'.split(),strict=True):
   q=b[k+'_V']
   assert (v is None and not q) or abs(float(q)-v)<1e-8
assert len(rows)==len(names)*54
if '--copies' in sys.argv:
 print('Test',len(names),len(limits),len(rows));sys.exit()
save('Matrices','Carte Fab Net Source SHA256',sources)
save('Marges','Carte Fab Coin Cu_C Voc_V Cellule_ohm Profil USB_A Phase ms BAT_V USB_V VIN_V SYS_V ALDO_V WROOM_V IO_V AV_V DV_V Echecs',limits)
save('Cas','Carte Fab Phases Phases_hors_limite',totals)
save('Capture','Carte Fab Phase Duree_ms Cuivre_mW BAT_A BAT_boucle_mV VSYS_boucle_mV WROOM_boucle_mV Marge_IO_mV Marge_AV_mV Marge_DV_mV Marge_WROOM_mV Marge_SYS_mV',phases)
save('Reseaux','Carte Fab Net Port Profil R70_mOhm Eff_A Pic_A Chute_max_mV P_propre_mW',rows)
out=[]
for x in rows:
 if x[0]!='H227':continue
 y,=[r for r in rows if r[0]=='H155' and r[1:5]==x[1:5]]
 out.append([*x[1:5],y[5],x[5],100*(x[5]/y[5]-1),y[8],x[8],y[9],x[9]])
save('AvantApres','Fab Net Port Profil R155_mOhm R227_mOhm Delta_pct Chute155_mV Chute227_mV P155_mW P227_mW',out)
