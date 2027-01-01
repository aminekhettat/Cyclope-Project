"""Étude de sensibilité. Réutilise les charges et le solveur statique H156."""
import sys,os
from pathlib import Path
here=Path.cwd()
os.chdir('../156-distribution')
sys.path.insert(0,str(Path.cwd()))
from scenarios import solve,wire,table
os.chdir(here)
def load(rev,cell,phase,voc):
 currents,vals=solve(min(rev,156),70,1,voc,cell,'Capture_TX',phase,0)
 ib=currents['BAT']
 vs=vals[2]
 # Majoration de la chute du tronc commun U1.34 vers U1.17.
 ld=currents['VSYS.LDO']
 buck=currents['VSYS.buck']
 a,b=wire('VSYS','LDO'),wire('VSYS','buck')
 return ib,vs,vs-1.1965*(a*ld+(a*b)**.5*buck)
elargi='elargi' in sys.argv
if elargi:
 import csv
 with open('Comparaison.csv') as f:
  valeurs={(r['Net'],r['Port']):float(r['R157_mOhm'])/1000 for r in csv.DictReader(f,delimiter=';')}
out=[]
for ref,io,aux,av,core,video in [('Fiche',.006,.018,.028,.064,.020),
 ('Acquisition_H156',.0128,.018,.035,.080,.020),('Pointe_H156',.060,.040,.040,.10,.020)]:
 for f in (.094144,.2942):
  r=lambda n,t:1.1965*(valeurs.get((n,t),wire(n,t)) if elargi else wire(n,t))
  drop_io=(io+aux)*(r('AL1','io')+.175)+io*(r('DOVDD','io')+r('GND','io'))+f*(io+core/2)
  drop_a=av*(r('AL2','analogique')+.175+r('AVDD','analogique')+r('GND','analogique')+f)
  drop_d=core*(r('DVDD','coeur')+r('GND','coeur'))+f*(core+io/2)
  for rev in ((157,) if elargi else (155,156)):
   for cell in (.14,.40):
    for tx in (False,True):
     phase=(.1,.355 if tx else .095,core,video,io,aux,av,0)
     ib,vs,aldo=load(rev,cell,phase,3.32)
     for name,v,err in [('actuel',2.8,.03),('tri_hypothetique',2.8,.01),('hausse_theorique',2.9,.03)]:
      # Même tension sur les deux ALDO. Aucune écriture de registre.
      need=max(2.7+drop_io,2.6+drop_a)
      def possible(voc):
       _,s,x=load(rev,cell,phase,voc)
       return s>=3.2 and x>=need+.30
      lo,hi=3,4.2
      feasible=possible(hi)
      if feasible:
       for _ in range(25):
        mid=(lo+hi)/2
        if possible(mid):hi=mid
        else:lo=mid
      reg=min(v*(1-err),aldo-.30)
      d=1.47-drop_d-1.425
      out.append([rev,ref,f,cell,int(tx),name,ib,vs,aldo,1000*(reg-drop_io-2.7),1000*(reg-drop_a-2.6),1000*d,1000*(3-v*(1+err)),100*(1-need/2.8),hi if feasible else None,int(v*(1-err)>=need and d>=0 and v*(1+err)<=3 and feasible)])
table('Fenetre_bis' if elargi else 'Fenetre','Rev Profil FPC_ohm Cellule_ohm TX Hypothese BAT_A SYS_V ALDOIN_V IO_mV AV_mV Coeur_mV Haut_mV Dispersion_max_pct VOC_min_source_V Possible_statique',out)
assert len(out)==(72 if elargi else 144)
