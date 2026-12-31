"""Extraire uniquement les transitoires achevés dans les RAW LTspice réels."""
from pathlib import Path
import struct,re,sys,csv
for n in sys.argv[1:]:
 path=Path(n)
 d=path.read_bytes()
 p=d.index('Binary:\n'.encode('utf-16le'))+16
 s=d[:p].decode('utf-16le')
 cols=[l.split()[1] for l in s.split('Variables:\n')[-1].splitlines() if len(l.split())>1]
 fmt='<d'+(len(cols)-1)*'f'
 tags=re.findall(r'^\.step (.*)',path.with_suffix('.log').read_text(errors='replace'),re.M)
 rows=[]
 last=-1
 for row in struct.iter_unpack(fmt,d[p:len(d)-(len(d)-p)%struct.calcsize(fmt)]):
  t=abs(row[0])
  if t<last or last<0:
   a=dict(x.split('=') for x in tags[len(rows)].split())
  m=dict(zip(cols,row))
  if last<.00018<=t:
   a.update(pl=m['V(pw)'],el=m['V(io)'])
  if last<.00039<=t:
   a.update(ph=m['V(pw)'],eh=m['V(io)'],backp=m['I(Vint)'],backe=m['I(Vesp)'])
  if abs(t-.0004)<1e-12 and 'eh' in a:rows.append(a.copy())
  last=t
 assert len(set((a['corner'],a['typ'],a['fault']) for a in rows))==len(rows)
 with open(path.stem+'-partiel.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0],delimiter=';',lineterminator='\n')
  w.writeheader()
  w.writerows(rows)
 print(path.stem,len(rows))
