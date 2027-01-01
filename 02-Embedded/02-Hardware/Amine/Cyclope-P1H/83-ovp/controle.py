"""Seuils ramenés à la prise et vérifications des mesures LTspice."""
import csv,itertools,re,math
from pathlib import Path
def save(name,rows):
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
rows=[]
for d in [.001,.0035,.005,.01]:
 for signs in itertools.product([-1,1],repeat=5):
  x,y,z,p,q=signs
  a,b,c=12100*(1+x*d),316*(1+y*d),1000*(1+z*d)
  ia,ib=p*25e-9,q*25e-9
  def uv(v):return v+a*(ia+(v+c*ib)/(b+c))
  def ov(v):return v+(b+a)*(v/c+ib)+a*ia
  for s in [-1,1]:
   low,high,back=(.397,.400,.387) if s==-1 else (.403,.413,.400)
   rows.append(dict(d=d,ra=a,rb=b,rc=c,ia=ia,ib=ib,corner=s,cutUV=uv(low),startUV=uv(high),cutOV=ov(low),backOV=ov(back)))
save('seuils',rows)
stats=[]
for d in sorted({r['d'] for r in rows}):
 group=[r for r in rows if r['d']==d]
 out={'dispersion':d}
 for name in ['cutUV','startUV','cutOV','backOV']:
  for fn in (min,max):out[name+'_'+fn.__name__]=round(fn(r[name] for r in group),6)
 stats.append(out);print(*out.values())
save('plages',stats)
assert len(rows)==256
# Rs reliant EN à une sortie basse. Courant dans Rs = (Vin-Ven)/R4 - Ven/R16.
def rs(vin,ven,vol):return (ven-vol)/((vin-ven)/24900-ven/10000)
bounds=[]
for v in [4.1,5.5,9,20,27.5]:
 bounds.append(dict(V=v,minimum_maintien=rs(v,.74,0),maximum_inhibition_ideal=rs(v,1.076,0),maximum_inhibition_VOL025=rs(v,1.076,.25)))
save('maintien',bounds)
assert bounds[1]['minimum_maintien']>bounds[3]['maximum_inhibition_ideal']
print(bounds[1],bounds[3])
def read(n):
 text=Path(n+'H83.log').read_text()
 assert 'Total elapsed time:' in text and 'failed' not in text.lower()
 out={m[1]:float(m[2]) for m in re.finditer(r'^([a-z]+\d*): .*?(?:=| AT )([-+\deE.]+)(?: |$)',text,re.M)}
 for k,v in re.findall(r"^(trip[0-9]*): .* AT ([0-9.e+-]+)",text,re.M):out[k]=float(v)
 return out
r=read('fenetre')
assert r['maxen']>5 and r['cutoff']<.45 and r['back']>1.223 and r['brown']<.45
if Path('rapideH83.log').is_file():
 t=read('rapide')
 vals=[]
 for i,cap in enumerate([5,1000,2200,4700],1):
  vals.append(dict(C_pF=cap,Rs_ohm=.1 if i==1 else 1000,**{k:t[k+str(i)] for k in 'init peak trip hold back shock off sink last'.split()}))
 save('rapide',vals)
assert len(vals)==4 and all(.0004<v['trip']<.0005 for v in vals)
assert vals[0]['shock']>6.5 and vals[0]['sink']>.01
assert vals[2]['shock']<5 and vals[2]['sink']<.01
cold=read('froid')
assert cold['cold']<1.076 and cold['hold']<.45 and cold['normal']>1.223
assert Path('usb.csv').read_bytes()==Path('../82-entree/usb.csv').read_bytes()
assert Path('kicad.csv').read_bytes()==Path('../82-entree/kicad.csv').read_bytes()
base=[12100,316,1000]
faults=[]
for i in range(-1,3):
 for typ,val in ([('sain',0)] if i<0 else [('ouvert',1e12),('court',.001)]):
  res=base.copy()
  if i>=0:res[i]=val
  for v in [4.1,5,5.25,5.6,9,20,27.5]:
   current=v/sum(res)
   va,vb=current*sum(res[1:]),current*res[2]
   state='hors plage' if max(va,vb)>6.5 else ('inhibe' if va<.397 or vb>.403 else ('autorise' if va>.413 and vb<.387 else 'indéterminé'))
   faults.append(dict(composant='ABC-'[i],mode=typ,USB5=v,INA=va,INB=vb,sorties=state,Pmax_mW=max(res)*current**2*1e3))
assert len(faults)==49
save('defauts',faults)
with open('../44-temperature/occupation.csv') as f:
 areas={r['ref']:float(r['encombrement_mm2']) for r in csv.DictReader(f,delimiter=';')}
print('mm²',areas['U441']+4*areas['R441']+areas['C444'])
assert any(x['mode']=='ouvert' and x['composant']=='B' and x['USB5']==5.6 and x['sorties']=='autorise' for x in faults)
assert stats[1]['cutOV_min']>5.25 and stats[1]['cutOV_max']<5.5 and stats[1]['backOV_min']>5
assert stats[-1]['cutOV_min']<5.25 and stats[-1]['cutOV_max']>5.5
for n in ('fenetre','rapide','froid'):
 assert 'Emission coefficient' in Path(n+'H83.log').read_text()
print('3 bancs, 256 coins statiques, 49 états, 4 interfaces')
