"""Comparer le courant et l'entrée filtrée de l'INA300 sur le même incident."""
import csv,sys,numpy as np
from pathlib import Path
src=Path(sys.argv[1])
with src.open('rb') as f:header=f.read(1700).split('Binary:\n'.encode('utf-16le'))[0]
assert 'No. Variables: 9' in header.decode('utf-16le')
for i,name in enumerate('time V(attente) V(local) V(moins) V(on) V(plus) V(q) I(R1) I(Rcc)'.split()):
 assert f'\t{i}\t{name}\t' in header.decode('utf-16le')
a=np.memmap(src,dtype=[('t','<f8'),('v','<f4',8)],mode='r',offset=len(header)+16)
time=abs(a['t'])*1e3
idx=np.r_[0,np.flatnonzero(np.diff(time)<0)+1,len(time)]
rows=list(csv.DictReader(open('verrou.csv'),delimiter=';'))
assert len(idx)==len(rows)+1
f=open('mesure.svg','w')
def s(txt):print(txt,file=f)
s('<svg xmlns="http://www.w3.org/2000/svg" width="900" height="470" viewBox="0 0 900 470"><rect width="900" height="470" fill="#fafafa"/><g font-family="DejaVu Sans" fill="#18354b">')
def label(x,y,t,z=14,c='#18354b'):
 s(f'<text x="{x}" y="{y}" font-size="{z}" fill="{c}">{t}</text>')
label(34,34,'Cyclope  ·  Détection d’une fuite de 100 Ω',23)
label(35,62,'SYS 3,2 V    /    Bouton relâché    /    Filtre 11 µF    /    Cas LTspice à seuil haut')
label(35,91,'Tension sur R1',15,'#186780');label(236,91,'Tension filtrée',15,'#bc4e18')
label(436,91,'Seuil de 26,24 mV',15,'#6d478f')
def X(t):return 80+(t-23.5)*155
def Y(v):return 365-6*v
for x in [24,25,26,27,28]:
 s(f'<path d="M{X(x)} 115 V365" stroke="#d0dbe1"/>');label(X(x)-7,388,x)
for v in [0,10,20,30,40]:
 s(f'<path d="M80 {Y(v)} H855" stroke="#d0dbe1"/>');label(42,Y(v)+5,v)
label(40,114,'mV');label(797,388,'ms')
for i,r in enumerate(rows):
 if not all(float(r[k])==v for k,v in dict(alim=3.2,pont=100,coin=1,bouton=0,pente=1e-6).items()):continue
 t=time[idx[i]:idx[i+1]];v=a['v'][idx[i]:idx[i+1]].astype(float)
 trip=t[np.where(v[:,5]>.5)[0][0]]
 assert 24<trip<29
 level=1252.4*.02015+1
 print('Cas',i+1,'bascule à',trip,'ms')
 print('Minimum R1 après la coupure en mV',min(v[:,6]*990))
 s('<defs><clipPath id="positive"><rect x="78" y="112" width="780" height="255"/></clipPath></defs>')
 label(35,455,'La décharge QOD inverse brièvement le courant. Minimum hors cadre de −125,7 mV sur R1.',13)
 for values,color in [(v[:,6]*990,'#186780'),((v[:,4]-v[:,2])*1000,'#bc4e18')]:
  curve=' '.join(f'{X(z):.2f},{Y(h):.2f}' for z,h in zip(t,values) if 23.5<=z<=28.5)
  s(f'<polyline clip-path="url(#positive)" points="{curve}" fill="none" stroke="{color}" stroke-width="2.4"/>')
 s(f'<path d="M80 {Y(level)} H855" stroke="#6d478f" stroke-dasharray="6,5"/>')
 label(X(24)-19,121,'Fuite')
 label(X(trip)-35,121,'Coupure')
 label(35,432,f'Cas {i+1}     /     Défaut à 24 ms     /     Alarme mémorisée après {trip-24:.3f} ms'.replace('.',','))
 break
else:raise AssertionError
s('</g></svg>');f.close()
