"""Extraction compacte des porteurs de courant du banc corrigé. Les traces restent hors Git."""
from pathlib import Path
src=Path('../279-dynamique/local.py').read_text()
exec(src[:src.index(' for a,b in bands:')].replace(' if t[-1]<390:continue',' if key!="RetourH227":continue'))
assert key=='RetourH227' and t[-1]>=603
end=max(x for x in [603,610,625,650,700,703,799] if t[-1]>x)
x,i,s,a,radio,output=cut(550,end,[t,il,ib,aux,w,u])
m=np.stack([x,i,s,a,radio,output],axis=1)
assert np.all(np.diff(x)>0)
raw=('us;WROOM_A;Source_A;Aux_A;U4_V;U3_V\n'+''.join(';'.join(map(str,row))+'\n' for row in m)).encode()
digest=hashlib.sha256(raw).hexdigest()
dest=Path.home()/'.cache/cyclope-validation/H281'
dest.mkdir(exist_ok=True,parents=True)
p=dest/(digest+'.csv.gz')
if not p.exists():
 with p.open('xb') as f:f.write(gzip.compress(raw,compresslevel=2,mtime=0))
assert gzip.decompress(p.read_bytes())==raw
save('Trace','Debut_us Fin_us Points SHA256_CSV SHA256_CIR',[[550,end,len(x),digest,sha]])
print(end,len(x),i.max())
