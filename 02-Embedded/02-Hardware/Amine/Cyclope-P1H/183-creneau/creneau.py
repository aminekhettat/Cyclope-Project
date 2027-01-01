"""Tester une politique SCCB sur les matrices H174, sans toucher aux registres du capteur."""
from pathlib import Path
import sys,os
root=Path.cwd()
os.chdir('../174-horloge')
sys.path.insert(0,str(Path.cwd()))
import modele174 as m
from collections import defaultdict
rows=[];bilan=[]
for rev,path in [(164,'../161-bord'),(179,'../179-diagonale'),(182,'../182-couloir')]:
 if rev==182:
  orig=m.matrix
  vals=m.read(path+'/182-V33-0.11.csv')
  z33={i['Port']:{j['Port']:float(i[j['Port']])/1000 for j in vals} for i in vals}
  m.matrix=lambda net,rev,fine:z33 if net=='V33' else orig(net,rev,fine)
  cible=m.read(path+'/Marges.csv')
 r=float(m.read(path+'/AL1-0.02.csv')[0]['R_mOhm'])/1000
 m.new['AL1','io']=r
 ref=m.read('Grille.csv')
 for typ in ('Trame','PCLK_seul','Silence_DVP'):
  group=defaultdict(list)
  for index,z in enumerate(ref):
   x,p,act,cl,tx=[float(z[k]) for k in ('XCLK','PCLK','Activite','Charge_pF','TX')]
   bus=z['Bus']
   if typ!='Trame' and bus=='Repos':continue
   if typ=='Silence_DVP':p=0
   if typ!='Trame':act=0
   a,b,pull,r95=m.courants(x,p,act,cl,bus)
   v=m.point(a,b,pull,r95,bus=='ACK',int(tx))
   margin=1000*(v[6]-2.705)-40*v[13]
   if rev==164 and typ=='Trame':assert abs(margin-float(z['Marge40_mV']))<1e-7
   if rev==182 and typ=='Trame':assert abs(margin-float(cible[index]['Marge40_mV']))<1e-7
   rows.append([rev,typ,*list(z.values())[:6],p,act,sum(b.values())*1000,v[12],margin,margin-40*v[13]])
   group[bus].append(rows[-1])
  for bus,s in group.items():
   for x in (20,24):
    q=[t for t in s if float(t[2])==x]
    bilan.append([rev,typ,bus,x,len(q),*[sum(t[j]>=0 for t in q) for j in (-2,-1)],min(t[-3] for t in q),min(t[-2] for t in q),max(t[-2] for t in q)])
    print(*bilan[-1])
assert len(rows)==1008
os.chdir(root)
m.emit('Cas','Carte Fenetre XCLK PCLK_nom Activite_nom Charge_pF TX Bus PCLK_effectif Activite_effective TXUB_mA MaxBoucle_mOhm Garde40_mV Garde80_mV',rows)
m.emit('Bilan','Carte Fenetre Bus XCLK N Passe40 Passe80 Boucle_pire_mOhm Min40_mV Max40_mV',bilan)
