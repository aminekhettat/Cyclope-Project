"""Ne compter que les balayages atteignant le terme de 2,4 ms."""
import csv,struct,re,sys
from pathlib import Path
src=Path(sys.argv[1])
def snapshot(n,limit):
 raw=(src/(n+'.raw')).read_bytes()
 h,b=raw.split('Binary:\n'.encode('utf-16le'),1)
 header=h.decode('utf-16le')
 cols=[l.split()[1] for l in header.splitlines() if l.startswith('\t')]
 assert 'real forward stepped' in header and cols[0]=='time'
 params=[dict(x.split('=') for x in s.split()) for s in re.findall(r'^\.step (.*)',(src/(n+'.log')).read_text(),re.M)]
 fmt='<d'+(len(cols)-1)*'f'
 size=struct.calcsize(fmt)
 step=0
 pts=[]
 def complete():
  if n=='communH63':
   assert pts[-1]['time']>=.002449
   group=[x for x in pts if .00199<=x['time']<=.00244]
   active=min(pts,key=lambda r:abs(r['time']-.00199))
   return [step+1,*[params[step][k] for k in ['cas','fall','kill','charge']],
    *[round(active['V(out'+c+')'],5) for c in 'iad'],
    *[round(max(-x['I(V'+c+')'] for x in group)*1000,5) for c in ['io','a','d']],
    round(max(x['I(Vbus)'] for x in group)*1000,5),
    *[round(max(x['V(out'+c+')']-x['V(island)'] for x in group),5) for c in 'iad']]
  assert pts[-1]['time']>=.002399
  group=[x for x in pts if .000999<=x['time']<=.00149]
  active=min(pts,key=lambda r:abs(r['time']-.00039))
  ok=1.425<active['V(out)']<1.575
  return [n,step+1,'initial_OK' if ok else 'REJET',*[params[step][k] for k in ['test','load','fall']],round(active['V(out)'],6),
    round(max(-x['I(Vsense)'] for x in group)*1000,6),round(max(x['V(out)']-x['V(local)'] for x in group),6),
    round(max(x['V(en)']-x['V(local)'] for x in group),6),round(pts[-1]['V(out)'],6)]
 for row in struct.iter_unpack(fmt,b[:len(b)//size*size]):
  t=abs(row[0])
  if pts and t<pts[-1]['time']:
   yield complete()
   step+=1
   if step==limit:return
   pts=[]
  pts.append(dict(zip(cols,(t,*row[1:]))))
 if pts and pts[-1]['time']>=.002399:yield complete()
with open('partiels.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('banc cas controle test charge_ohm chute_s actif_V retour_mA ecart_V EN_moins_VIN_V fin_V'.split())
 for p,n in [('retourH63',8),('coeurH63',15)]:
  a=list(snapshot(p,n))
  assert len(a)==n
  w.writerows(a)
with open('commun.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('cas iso chute_s retard_s charge_ohm IO_V A_V D_V retourIO_mA retourA_mA retourD_mA retourSource_mA ecartIO_V ecartA_V ecartD_V'.split())
 a=list(snapshot('communH63',12))
 assert len(a)==12
 w.writerows(a)
