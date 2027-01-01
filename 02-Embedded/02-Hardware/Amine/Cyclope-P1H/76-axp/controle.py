from audit import *
from io import StringIO
from itertools import product
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def run(p,n):
 s=Path(p+'.log').read_text().lower()
 assert 'total elapsed time' in s and not any(k in s for k in ('warning:', 'failed','error:'))
 return lire(p,n)
rows=run('seuilH76',64)
for r in rows:
 d,f,l,p=[float(r[k]) for k in ('d','frac','level','prot')]
 r['us']=1e3*r['peak'];r['attendu_us']=d*f if l<.85 else 0
 r['erreur_us']=abs(r['us']-r['attendu_us'])
 assert r['erreur_us']<.5 and r['zero']<1e-6 and r['uvp']==int(l<.85 and f>1 and p==1),r
save('seuils',rows)
print('UVP',sum(r['uvp'] for r in rows),max(r['erreur_us'] for r in rows))
base=dict.fromkeys(keys,0);base['23']=63
header='registre_hex;valeur_hex\n'
Path('releve.csv').write_text(header+''.join(k+';\n' for k in keys))
valid=header+''.join(f'{k};{base[k]:02X}\n' for k in keys)
assert read(StringIO(valid))==base
for s in [valid[:-6],valid+'20;00\n',valid+'AB;00\n',valid.replace('20;00','20;GG'),Path('releve.csv').read_text()]:
 try:read(StringIO(s))
 except ValueError:continue
 raise AssertionError('lecture indue')
for digits in product(range(4),repeat=5):
 a,b,c,e,g=digits
 fastmask=sum(2**i for i,v in enumerate(digits) if v!=3)
 for mode,mask in product(range(4),range(32)):
  d={**base,'28':64*e+16*c+4*b+a,'29':252+g,'2A':255,'2B':64*mode+15,'80':mask}
  n,f,codes,m=decode(d)
  assert (n,f,tuple(codes[:5]),m)==(mask,fastmask if mode else 0,digits,mode)
for i in range(9):
 d={**base,'90':(1<<i)&255,'91':(1<<i)>>8}
 assert decode(d)[0]==1<<(i+5)
for i in range(14):
 d={**base,'28':255,'29':255,'2A':255,'2B':207}
 d[keys[5+i//4]]-=3*4**(i%4)
 assert decode(d)[1]==1<<i
tests=[('inactif',{}),('USB',{'20':4,'21':32}),('rapide',{'2B':128}),('réveil',{'26':20,'2B':64}),('tout inhibé rapide',{'28':255,'29':255,'2A':255,'2B':207}),('auxiliaires',{'90':192,'91':1}),('protection dégradée',{'23':30,'80':1})]
save('diagnostics',[dict(cas=k,**report({**base,**v})) for k,v in tests])
print('131072 combinaisons, 23 tests de bits individuels, 5 rejets')

def index(name):
 with open(name+'.csv') as f:rows=list(csv.DictReader(f,delimiter=';'))
 data={tuple(int(r[k]) for k in ('l2n','l3n','ceff','trns')):r for r in rows}
 assert len(rows)==len(data)>0
 return data
refs=index('reference')
assert set(refs)==set(product([1,4,8],[1,4,8],[8,15,22],[20,100,500]))
for (a,b,c,t),r in refs.items():
 for k in ('vmin','vmax','local_min','local_max'):
  assert abs(float(r[k])-float(refs[b,a,c,t][k]))<1e-6
for name,cols in [('boucleH76',('vmin','vmax')),('procheH76',('local_min','local_max'))]:
 idx=index(name)
 delta=[]
 for key,r in idx.items():
  delta.append(max(abs(float(r[k])-float(refs[key][c])) for k,c in zip(('vmin','vmax'),cols)))
 print(name,len(idx),'écart maximal en mV',max(delta)*1000)
 if name=='procheH76':assert max(delta)<.005
 else:assert max(delta)>.05
for a,b in [(1,1),(8,1),(8,8)]:
 print(a,b,refs[a,b,8,20])
assert len(index('boucleH76'))>=73
assert set(index('procheH76'))==set(refs)
measurements=run('procheH76',81)
for r in measurements:
 key=tuple(int(r[k]) for k in ('l2n','l3n','ceff','trns'))
 for field in ('vmin','vmax','i2','i3'):
  assert abs(float(idx[key][field])-r[field])<.001,(key,field)
