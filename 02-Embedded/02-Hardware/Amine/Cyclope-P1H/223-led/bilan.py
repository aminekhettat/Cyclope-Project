import csv,difflib
from pathlib import Path
def lire(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def emit(n,cols,rows):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(cols.split());w.writerows(rows)
paths=[Path(p)/'Cyclope.kicad_pcb' for p in ('../164-diodes/Renfort','Voyant')]
diff=[r[1:].strip() for r in difflib.unified_diff(*(p.read_text().splitlines() for p in paths),n=0) if r.startswith(('+\t','-\t'))]
assert len(diff)==18 and diff.count('(width 0.11)')==diff.count('(width 0.13)')==9
dm=sum(float(t['Apres_mm2'])-float(t['Avant_mm2']) for t in lire('Surfaces.csv'))*.035*.00896
rows=[]
for r in lire('../187-bilan/Comparaison.csv'):
 n,p,h=r['Net'],r['Port'],r['Pas_mm']
 a,b=[float(r['R20_mOhm_'+rev]) for rev in ('155','164')]
 z=b
 if n in ('CHGLED','VRTC'):
  def ohm(rev,step):return float(lire(f'{rev}-{n}-{step}.csv')[0]['R_mOhm'])
  assert b==ohm(164,h)
  z=ohm(223,h)
  assert z<b and abs(ohm(223,'0.02')/z-1)<.001
 rows.append([*list(r.values())[:9],a,b,z,100*(z/a-1),100*(z/b-1),1.1965*z,1.1965*z*float(r['Pic_A']),1.1965*z*float(r['Eff_A'])**2])
assert len(rows)==27
emit('Trajets','Net Port Source Charge Profil Moy_A Eff_A Pic_A Pas_mm R155_mOhm R164_mOhm R223_mOhm Delta155_pct Delta164_pct R70_mOhm Pic70_mV P70_mW',rows)
print('Gain µV',sum((r[10]-r[11])*1.1965*float(r[7])*1000 for r in rows),'masse mg',dm*1000)
