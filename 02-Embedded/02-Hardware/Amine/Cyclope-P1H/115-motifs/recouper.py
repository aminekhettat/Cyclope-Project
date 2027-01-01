from generer import *
import re
root=Path(sys.argv[1])
key='motifsH115'
assert (root/(key+'.cir')).read_bytes()==Path(key+'.cir').read_bytes()
head,binary=(root/(key+'.raw')).read_bytes().split('Binary:\n'.encode('utf-16le'),1)
cols=[x.split()[1].lower()[2:-1] for x in head.decode('utf-16le').splitlines() if x.startswith('\t')][1:]
data=np.frombuffer(binary,dtype=[('t','<f8'),('v','<f4',120)])
x=abs(data['t'])*1e9
assert abs(x[-1]-32)<1e-4 and np.min(np.diff(x))>=0
v=dict(zip(cols,data['v'].T,strict=True))
log=Path(key+'.log').read_text()
assert 'Total elapsed time:' in log and 'failed' not in log.lower()
out=[]
for j,q in enumerate(selection()):
 model=trace(par(q),pattern(q))
 for n,z in zip(names+['g'],model,strict=True):
  y=v['g'+str(j) if n=='g' else n+'x'+str(j)]
  d=(np.interp(x,t,z)*2.52+(0 if n=='g' else .14))-y
  minimum=float(y[(x>=4)&(x<=30)].min())
  if n==q['voie']:
   measured=float(re.search('^mini'+str(j)+r': [^=]+=(\S+)',log,re.M).group(1))
   assert abs(minimum-measured)<1e-5
   print(j,n,round(measured,6),q['V280'])
  out.append(dict(cas=j,voie=n,min_V=minimum,max_V=float(y.max()),ecart_mV=1000*max(abs(d))))
save('ecarts',out)
print('Erreur maximale mV',max(q['ecart_mV'] for q in out))
