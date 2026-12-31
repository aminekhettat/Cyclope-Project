"""Extraire les repères KiCad réellement raccordés et contrôler les scénarios électriques."""
import sys,csv,math,pcbnew as k
from pathlib import Path
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def sauver(n,rows):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
b=k.LoadBoard('../../Cyclope-P1E/Dossier/P1A.kicad_pcb')
def net(n,p):
 return next(a.GetNetname().split('/')[-1] for a in b.FindFootprintByReference(n).Pads() if a.GetNumber()==str(p))
for n,p,q,r in [('SDA',39,24,'R12'),('SCK',40,25,'R13')]:
 assert net('U1',p)==net('U4',q)==net(r,1)==n and net(r,2)=='V33'
 assert b.FindFootprintByReference(r).GetValue()=='2k2'
assert net('U3',1)==net('U1',15)=='VLOGIC' and net('U3',10)=='VSYS'
print('P1E, bus direct R12 R13 sur V33, EN alimenté par VLOGIC, entrée VSYS')
g=k.LoadBoard('../../Cyclope-P1G/90-fronts/KiCad/Marge/Principal.kicad_pcb')
rows=[]
for carte,proj,refs in [(b,'P1E','U1 U2 U3 R12 C17 C25'),(g,'G90','U101 U102 U103 U104 U202 U303 U301 U401')]:
 for ref in refs.split():
  obj=carte.FindFootprintByReference(ref)
  box=obj.GetBoundingBox(False,False)
  x,y=k.ToMM(box.GetSize())
  rows.append(dict(carte=proj,repere=ref,valeur=obj.GetValue(),dx=round(x,3),dy=round(y,3),rectangle_mm2=round(x*y,3)))
sauver('empreintes',rows)
a=lire('niveauxH02',144)
for r in a:
 for key,R in [('tra',2200),('trb',float(r['rp']))]:
  assert abs(r[key]-math.log(7/3)*float(r['charge'])/(1/R+1/float(r['pu'])))<1e-9
sauver('niveauxH02',a)
for R in [1e9,2200]:
 t=[x for x in a if float(x['rp'])==R]
 print('R B',R,'cas',len(t),'temps max ns A/B',*[round(max(x[q] for x in t)*1e9,2) for q in ('tra','trb')],'au-delà de 300 et 1000 ns',*[sum(max(x['tra'],x['trb'])>v for x in t) for v in (300e-9,1e-6)],'courant max mA',round(1000*max(x['puits'] for x in t),3))
catalogue={x['code']:x for x in csv.DictReader(open('catalogue.csv',encoding='utf-8-sig'),delimiter=';')}
assert len(catalogue)==49
base={c:int(r['unite_comparee']) for c,r in catalogue.items() if int(r['unite_comparee'])}
assert len(base)==34 and sum(base.values())==84
assert all(catalogue[c]['verdict']=='catalogue' for c in base)
for nom,items in [('P1E',base),('Adaptation seule',{'C337496':1,'C1525':2,'C25879':2}),('Adaptation et LDO',{'C337496':1,'C1525':2,'C25879':2,'C2877863':1,'C52923':2}),('Charge et jauge séparées',{'C54313':1,'C2682616':1})]:
 print(nom,'USD catalogue',*[round(sum(int(q)*float(catalogue[c][p]) for c,q in items.items()),5) for p in ('min_USD','max_USD')])
