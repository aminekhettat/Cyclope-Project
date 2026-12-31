"""Comparer les RAW transitoires standards de LTspice. Argument 1 = dossier des RAW."""
import re,sys
from pathlib import Path
import numpy as np
def serie(n):
 raw=Path(sys.argv[1],n+'81.raw').read_bytes()
 txt,b=raw.split('Binary:\n'.encode('utf-16le'),1)
 hdr=txt.decode('utf-16le')
 noms=re.findall(r'^\s*\d+\s+(\S+)\s+\w+',hdr,re.M)
 a=np.frombuffer(b,dtype=[(k,'<f8' if i==0 else '<f4') for i,k in enumerate(noms)])
 assert len(a)==int(re.search('Points: +([0-9]+)',hdr)[1])
 t=abs(a['time'])
 steps=np.split(a,np.flatnonzero(np.diff(t)<0)+1)
 cases=re.findall(r'^\.step (.*)',Path(n+'81.log').read_text(),re.M)
 assert len(steps)==len(cases)==27
 return next(x for x,c in zip(steps,cases) if dict(y.split('=') for y in c.split())==dict(coin='1',scen='1',fin_chaud='5'))
p=serie('avantchaud');q=serie('chaud')
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="535" viewBox="0 0 1040 535"><rect width="100%" height="100%" fill="#f7fafb"/><g font-family="sans-serif" font-size="16" fill="#122841">']
def label(x,y,msg,z=16):
 s.append(f'<text x="{x}" y="{y}" font-size="{z}">{msg}</text>')
label(28,38,'Après la coupure thermique, que fait le relâchement du bouton ?',25)
label(28,67,'LTspice   /   SYS alimenté   /   coin nominal   /   même geste sur les deux cartes')
def xx(t):return 200+(t-3.6)*325
for t,msg,y in [(3.8,'Appui',99),(4.2,'Défaut',123),(5,'Fin du défaut',99),(5.4,'Relâchement',123)]:
 x=xx(t)
 s.append(f'<path d="M{x} {y+6}V465" stroke="#8ba3ad" stroke-dasharray="4 4"/>')
 label(x-12,y,msg)
 label(x-16,489,str(t).replace('.',',')+' s')
for i,(a,k,msg,haut,col) in enumerate([(p,'V(arm)','80   Armement',1,'#007366'),(q,'V(arm)','81   Armement',1,'#a33614'),(p,'V(en)','80   EN',2.2,'#007366'),(q,'V(en)','81   EN',2.2,'#a33614')]):
 y=205+82*i
 label(25,y-22,msg)
 label(25,y-2,'état logique' if haut==1 else '0 à 2,2 V',13)
 t=np.arange(3.6,6.001,.001)
 v=np.interp(t,abs(a['time']),a[k])
 if k=='V(en)':
  print(msg,v[800],v[-1])
  assert v[800]<.4 and (v[-1]>1.2 if a is q else v[-1]<.4)
 pts=[(round(xx(x),1),round(y-47*u/haut,1)) for x,u in zip(t,v)]
 line=' '.join(f'{x},{u}' for j,(x,u) in enumerate(pts) if j==0 or j==len(pts)-1 or not pts[j-1][1]==u==pts[j+1][1])
 s.append(f'<path d="M200 {y}h780" stroke="#ccd4de"/><polyline points="{line}" fill="none" stroke="{col}" stroke-width="3"/>')
label(28,519,'ARM est normalisé entre 0 et 1. EN est la tension simulée à l’entrée de la carte principale.',14)
Path('reprise.svg').write_text('\n'.join(s+['</g></svg>']))
