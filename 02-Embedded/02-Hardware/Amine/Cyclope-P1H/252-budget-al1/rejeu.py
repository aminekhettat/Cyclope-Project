"""Rejeu du test IO H236, à réseau aval inchangé. Valeurs cibles sans présumer un composant."""
from pathlib import Path
import sys,csv
sys.path.insert(0,str(Path('../236-marge-io').resolve()))
import marge as h
def read(n):
 with open(n) as f:return list(csv.DictReader(f,delimiter=';'))
rows=[]
for fab in ('J','P'):
 h.fab=fab
 x,=[r for r in read('Contributions.csv') if r['Fab']==fab and r['Pas_mm']=='0.02']
 for tx in (0,1):
  h.configuration(fab,tx)
  for kind,flex,sw in [('Total',20,175),('Borne_totale',20,175),('Total_etendu',20,175),('Total_etendu',10,175),('Total_etendu',20,60),('Total_etendu',10,100),('Total',10,40)]:
   al=float(x[kind])
   res=h.simulation(None,flex,12,total=al+sw)
   if kind=='Total' and flex==20:
    ref=next(r for r in read('../236-marge-io/Essais.csv') if r['Fab']==fab and int(r['TX'])==tx)
    assert abs(float(ref['Garde_IO_uV'])-res[0])<.001
   rows.append([fab,tx,kind,al,flex,sw,*res])
   print(fab,tx,kind,flex,sw,round(res[0],2),round(res[1],2),flush=True)
h.m.emit('Rejeu','Fab TX Geometrie AL1_mOhm Nappe_mOhm U151_mOhm Garde_IO_uV Garde_logique_uV Moyenne_IO_uV',rows)
