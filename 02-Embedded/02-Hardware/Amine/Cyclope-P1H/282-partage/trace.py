"""Extraction compacte des porteurs de courant du banc corrigé. Les traces restent hors Git."""
from pathlib import Path
src=Path('../279-dynamique/local.py').read_text()
exec(src[:src.index(' for a,b in bands:')].replace(' if t[-1]<390:continue',' if key!="RetourH227":continue'))
assert key=='RetourH227' and t[-1]>=603
end=max(x for x in [603,610,625,650,700,703,799] if t[-1]>x)
caps=re.findall(r'^(C\d+) (\w+) 0 (\d+)n Rser=20m$',net,re.M)
assert len(caps)==11
signals=[t,il,ib,aux,w,u,ir,y['V(vin)']]
names=['us','liaison','buck','aux','U4','U3','radio','VIN']
for tag,node,val in caps:
 v=y['V('+node+')'];tau=.02*float(val)*.001
 signals.append((v-filt(v,tau))/.02)
 names.append(tag)
x,*rest=cut(550,end,signals)
m=np.stack([x,*rest],axis=1)
assert np.all(np.diff(x)>0)
raw=(';'.join(names)+'\n'+''.join(';'.join(map(str,row))+'\n' for row in m)).encode()
digest=hashlib.sha256(raw).hexdigest()
dest=Path.home()/'.cache/cyclope-validation/H282'
dest.mkdir(exist_ok=True,parents=True)
p=dest/(digest+'.csv.gz')
if not p.exists():
 with p.open('xb') as f:f.write(gzip.compress(raw,compresslevel=2,mtime=0))
assert gzip.decompress(p.read_bytes())==raw
save('Trace','Debut_us Fin_us Points SHA256_CSV SHA256_CIR',[[550,end,len(x),digest,sha]])
print(end,len(x),m[:,1].max())
