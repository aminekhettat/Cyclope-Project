from controle import *
root=Path(sys.argv[1])
out=[]
for key in ('nappeH116','coupleH116'):
 assert (root/(key+'.cir')).read_bytes()==Path(key+'.cir').read_bytes()
 header,binary=(root/(key+'.raw')).read_bytes().split('Binary:\n'.encode('utf-16le'),1)
 cols=[x.split()[1].lower()[2:-1] for x in header.decode('utf-16le').splitlines() if x.startswith('\t')][1:]
 data=np.frombuffer(binary,dtype=[('t','<f8'),('v','<f4',132)])
 x=abs(data['t'])*1e9
 assert abs(x[-1]-40)<1e-4 and np.min(np.diff(x))>=0
 v=dict(zip(cols,data['v'].T,strict=True))
 log=Path(key+'.log').read_text()
 assert 'Total elapsed time:' in log and 'failed' not in log.lower()
 for j,(mode,state,r) in enumerate(cases()):
  z=calc(matrix(mode),r,state,x,capacitance(mode) if key.startswith('couple') else None)
  for i,name in enumerate(names):
   y=v[f'v{j}x{i}']
   if name=='pclk':
    measured=float(re.search('^mini'+str(j)+r': [^=]+=(\S+)',log,re.M).group(1))
    assert abs(y.min()-measured)<1e-5
   out.append(dict(banc=key,cas=j,mode=mode,R=r,motif=state,voie=name,Vmin=float(y.min()),Vmax=float(y.max()),ecart_mV=1000*max(abs(y-z[i]))))
 print(key,max(q['ecart_mV'] for q in out if q['banc']==key))
assert len(out)==264
save('ecarts',out)
