"""Comparer les plateaux LTspice au bilan résistif et aux conditions AXP."""
from pathlib import Path
import re,csv
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
s=Path('margeH84.log').read_text()
assert 'Total elapsed time:' in s and not re.search('error:|failed|warning:',s,re.I)
m={(int(i),int(j)):float(v) for i,j,v in re.findall(r'p(\d+)t(\d+): V\(ax\d+\)=([\d.]+)',s)}
assert len(m)==64
rows=[];limits=[]
for i,v,r,h in list(csv.reader(open('chemins.csv'),delimiter=';'))[1:]:
 i=int(i);v,r,h=map(float,(v,r,h))
 base=v-r*.0015
 path=r+.045+h
 def ceiling(u):return round((base-u)/path*1000,3)
 limits.append(dict(cas=i,source_V=v,cable_ohm=r,ajout_ohm=h,avant_DPM_haut_mA=ceiling(4.36*1.03),avant_DPM_nom_mA=ceiling(4.36),avant_VBAT4221_mA=ceiling(4.221+.15)))
 for j,a in enumerate((30,100,320,440,500,900,1500,30),1):
  u=m[i,j]
  err=abs(base-a*.001*path-u)
  assert err<1e-6
  rows.append(dict(cas=i,palier=j,demande_mA=a,prise_mA=a+1.5,AXP_V=round(u,6),erreur_uV=round(err*1e6,4),
      service=3.9<=u<=5.5,DPM_min_mV=round(1000*(u-4.36*.97),3),DPM_nom_mV=round(1000*(u-4.36),3),DPM_max_mV=round(1000*(u-4.36*1.03),3),charge_4200_mV=round(1000*(u-4.35),3),charge_4221_mV=round(1000*(u-4.371),3)))
 assert abs(m[i,1]-m[i,8])<1e-6
assert len(rows)==64 and len(limits)==8
save('marges',rows);save('plafonds',limits)
print('Écart maximal µV',max(x['erreur_uV'] for x in rows))
assert Path('usb.csv').read_bytes()==Path('../82-entree/usb.csv').read_bytes()
assert Path('kicad.csv').read_bytes()==Path('../82-entree/kicad.csv').read_bytes()
