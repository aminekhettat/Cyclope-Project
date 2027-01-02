"""Rejeu H236 avec résistance amont et résistances asymétriques de nappe."""
from pathlib import Path
import sys,csv
sys.path.insert(0,str(Path('../236-marge-io').resolve()))
import marge as h
def read(n):
 with open(n) as f:return list(csv.DictReader(f,delimiter=';'))
rows=[]
for fab in ('J','P'):
 h.fab=fab
 x,=[r for r in read('../252-budget-al1/Contributions.csv') if r['Fab']==fab and r['Pas_mm']=='0.02']
 for tx in (0,1):
  h.configuration(fab,tx)
  for sw in (31,175):
   for forward,ret in [(20,20),(10,10),(30,10),(10,30),(20,5),(5,20)]:
    vals={'Rflex':forward,'Rret':ret}
    for s in h.rc.lines:
     if s[0] in vals:s[3]=str(vals.pop(s[0])*h.m.kf*.001)
    assert not vals
    al=float(x['Total'])
    v=h.rc.sim(.001*(al+sw),1/12,.5,1000/24)
    io,logic,avg=(v[4]-2.705)*1e6,(min(v[5:10])-2.705)*1e6,(v[10]-2.705)*1e6
    if sw==175 and forward==ret==20:
     ref=next(r for r in read('../236-marge-io/Essais.csv') if r['Fab']==fab and int(r['TX'])==tx)
     assert abs(float(ref['Garde_IO_uV'])-io)<.001
    rows.append([fab,tx,sw,forward,ret,al,io,logic,avg])
    print(fab,tx,sw,forward,ret,round(io,2),round(logic,2),flush=True)
h.m.emit('Contacts','Fab TX RON_mOhm Aller_mOhm Retour_mOhm AL1_mOhm IO_uV Logique_uV Moyenne_IO_uV',rows)
