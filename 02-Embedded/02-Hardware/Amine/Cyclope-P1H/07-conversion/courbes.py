"""Extraction de traces LTspice au format binaire réel, avec enveloppe par µs."""
import sys,csv,numpy as np
from pathlib import Path
raw=Path(sys.argv[1]).read_bytes()
pos=raw.index('Binary:\n'.encode('utf-16le'))+16
h=raw[:pos].decode('utf-16le')
assert 'Flags: real forward stepped' in h
names=[line.split()[1] for line in h.split('Variables:\n')[1].splitlines() if line.startswith('\t')]
assert len(names)==10 and names[1:9]==['V(en)','V(esp)','V(load)','V(out)','V(pg)','V(vin)','I(L1)','I(Vsys)']
arr=np.frombuffer(raw,offset=pos,dtype=[('t','<f8'),('v','<f4',(9,))])
t=np.abs(arr['t'])
traces=np.split(arr,np.where(np.diff(t)<0)[0]+1)
assert len(traces)==3
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
checks=lire('extremesH07',3)
series=[]
with open('formes.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['test','debut_us']+[x+'_'+s for x in names[1:9] for s in ('min','max')])
 for j,q in enumerate(traces):
  x=np.abs(q['t'])*1e6
  assert abs(x[-1]-760)<.001
  v=q['v'][:,:8]
  mask=(x>=570)&(x<=675)
  assert abs(v[mask,1].min()-float(checks[j]['creux']))<.001
  print('Cas',j)
  for threshold in (3.116,2.9,2.807,2.6):
   d=np.diff(x)[v[:-1,5]<threshold].sum()
   print('SYS sous',threshold,'V (µs)',round(d,3))
  for drop in (.05,.2,.25):
   n=v[:,5]
   va=np.minimum(n-drop,2.8)-.007
   print('Chute',drop,'V, AVDD min quasi-statique',round(float(va.min()),4),'durée sous limite µs',round(np.diff(x)[va[:-1]<2.6].sum(),3))
  groups=np.split(v,np.searchsorted(x,np.arange(1,760)))
  band=np.array([np.stack((g.min(axis=0),g.max(axis=0)),axis=-1) for g in groups])
  for i,b in enumerate(band):w.writerow([j,i,*[round(float(z),6) for z in b.ravel()]])
  series.append(band)
# Affichage en deux panneaux, abscisses communes
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="640" viewBox="0 0 1000 640"><rect width="1000" height="640" fill="#fafafa"/><g font-family="sans-serif" fill="#123046">']
def label(x,y,t,k=15):
 s.append(f'<text x="{x}" y="{y}" font-size="{k}">{t}</text>')
label(42,38,'Cyclope GEN3   /   Alimentation pendant la pointe de 858 mA',23)
colors=['#007870','#bb4b05','#5c41ad']
for j,case in enumerate(['R et A · pack résistif','B · pack résistif','SYS haut · 4,4 V']):
 x0=80+290*j
 s.append(f'<rect x="{x0}" y="64" width="24" height="5" fill="{colors[j]}"/>');label(x0+34,72,case)
for top,col,lo,hi,title,thresholds in [(116,1,2.95,3.7,'ESP32-S3 (V)',[3,3.6]),(384,5,2.5,4.6,'Entrée TPS63802 (V)',[2.807,3.116])]:
 label(45,top-12,title,17)
 def y(z):return top+185*(hi-z)/(hi-lo)
 def x(i):return 90+4*(i-550)
 for z in [lo,*thresholds,hi]:
  yy=y(z)
  label(25,yy+5,str(z),13)
  s.append(f'<path d="M90 {yy}H930" stroke="#8594a1" stroke-dasharray="4 4"/>')
 for j,b in enumerate(series):
  q=b[550:760,col,:];pts=' '.join(f'{x(i+550)},{y(z):.2f}' for idx in (0,1) for i,z in (list(enumerate(q[:,idx]))[::1 if idx==0 else -1]))
  s.append(f'<polygon points="{pts}" fill="{colors[j]}" fill-opacity=".4" stroke="{colors[j]}" stroke-width="1.25"/>')
 for i in [550,570,600,625,650,675,700,725,750]:label(x(i)-10,top+205,str(i),13)
label(330,618,'Temps (µs) · minimum et maximum par µs')
s.append('</g></svg>')
Path('pointe.svg').write_text('\n'.join(s)+'\n')
