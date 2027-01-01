"""Franchissements du RAW LTspice. Les pentes de sortie IBIS ne donnent pas tpd."""
import csv,sys,struct,re
from pathlib import Path
drive=len(sys.argv)>2
raw=Path(sys.argv[1])/('driveH89.raw' if drive else 'avchH89.raw')
h,b=raw.read_bytes().split('Binary:\n'.encode('utf-16le'),1)
cols=[l.split()[1] for l in h.decode('utf-16le').splitlines() if l.startswith('\t')]
assert len(cols)==(56 if drive else 232)
t,*data=zip(*struct.iter_unpack('<d'+'f'*(len(cols)-1),b))
t=[abs(x)*1e9 for x in t]
assert t[-1]>26.999 and max(y-x for x,y in zip(t,t[1:]))<.01001
def times(v,h,up):
 return [t[i]+(h-a)*(t[i+1]-t[i])/(b-a) for i,(a,b) in enumerate(zip(v,v[1:])) if (a<h<=b if up else a>h>=b)]
with open('drive.csv' if drive else 'courbes.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Cas Port R_ohm Ligne Front VH VL Min_V Max_V Debut_ns Fin_ns Inversions Hors_bornes'.split())
 for label,v in zip(cols[1:],data):
  side,c,j,line=re.fullmatch(r'v\(([auf])(\d)([012]?)(d[0-7]|pclk|vsync|href)\)',label.lower()).groups()
  k=2 if drive else int(c);a=side=='a';vb=[3.3,3,3.6][k]
  lo,hi=(.35*1.425,.65*1.575) if a else (.25*vb,.75*vb)
  for up in ([True,False] if a else [side=='u']):
   first=times(v,lo if up else hi,up)
   last=times(v,hi if up else lo,up)
   assert first and last,(label,up)
   start=14.5 if a and not up else 2
   violation=min(v)<(0 if a else -.3) or max(v)>(3.6 if a else vb+.3)
   w.writerow([c,'A' if a else 'B',[20,35,47,65,85][int(c)] if drive else 0 if a else [0,22,47][int(j)],line,'H' if up else 'L',hi,lo,round(min(v),6),round(max(v),6),round(first[0]-start,5),round(last[-1]-start,5),len(first)+len(last)-2,int(violation)])
