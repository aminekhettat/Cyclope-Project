"""Lecture indépendante du binaire archivé, sans extrapolation des extrémités."""
import os,gzip,shutil,csv,hashlib,sys
from pathlib import Path
with open('Archive.csv') as f:r,=csv.DictReader(f,delimiter=';')
sha=r['SHA256_RAW']
p=Path.home()/'.cache/cyclope-validation/H250'/('Direct-'+sha+'.raw.gz')
raw=Path(os.environ['BS_SESSION_TMP'])/'Direct.raw'
b=gzip.decompress(p.read_bytes())
assert hashlib.sha256(b).hexdigest()==sha and len(b)==int(r['Octets'])
raw.write_bytes(b)
shutil.copyfile('Direct.cir',raw.with_suffix('.cir'))
sys.argv=[sys.argv[0],str(raw)]
code=Path('../248-commutation/amorcage.py').read_text()
exec(code[:code.index('rows=[]')])
assert q==int(r['Points']) and abs(t[-1]-800)<1e-8 and hashlib.sha256(c).hexdigest()==r['SHA256_CIR']
t[-1]=800.
def sig(k):return a['v'][:,indices[k]].astype(float)
pg=sig('V(pg)')
idx=np.flatnonzero((pg[:-1]<2)&(pg[1:]>=2))
assert len(idx)
j=idx[0]
rows=[['pgon',np.interp(2,pg[j:j+2],t[j:j+2])*1e-6,'s']]
for key,k,x,y,fn in [('dem','V(out)',0,550,max),('creux','V(radio)',600,700.1,min),('local','V(out)',600,700.1,min),('vinbas','V(vin)',600,700.1,min),('bobine','I(L1)',0,800,max),('haut','V(radio)',700.1,800,max),('mini','V(radio)',780,800,min),('maxi','V(radio)',780,800,max)]:
 z=sig(k)
 rows.append([key,fn(fn(z[(t>x)&(t<y)]),*np.interp([x,y],t,z)),'A' if key=='bobine' else 'V'])
tt=np.r_[650,t[(t>650)&(t<700)],700]
def port(k):return np.interp(tt,t,sig(k))
for key,z in [('perte',port('V(out)')-port('V(radio)')),('entree',-port('V(src)')*port('I(Vsys)')),('sortie',port('V(radio)')*port('V(rf)')+port('V(out)')*port('V(aux)'))]:
 rows.append([key,np.sum(np.diff(tt)*(z[1:]+z[:-1]))/100,'V' if key=='perte' else 'W'])
assert len(rows)==12 and all(np.isfinite(v) for _,v,_ in rows)
with open('Direct-brut.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['Mesure','Valeur','Unite','SHA256_RAW'])
 for k,v,u in rows:w.writerow([k,v,u,sha]);print(k,v)
for path in ('254-bobine/relever','248-commutation/paliers','266-energie/relachement'):
 folder,script=path.split('/')
 os.chdir('../'+folder)
 code=Path(script+'.py').read_text()
 exec(compile(code,script+'.py','exec'),{'__name__':'__main__'})
