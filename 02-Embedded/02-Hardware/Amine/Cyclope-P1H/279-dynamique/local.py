"""Rejeu des tensions au superviseur avec impédances de transfert résistives."""
from pathlib import Path
src=Path('../271-banc/fenetres.py').read_text()
exec(src[:src.index('for s in sys.argv')])
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(r)
for arg in sys.argv[1:]:
 p=Path(arg)
 if p.suffix=='.raw':
  name=p.stem;raw=p.read_bytes()
 else:
  r,=read(p);name=p.stem.split('-')[0]
  folder='H271' if name.startswith('Retour') else 'H256'
  raw=gzip.decompress((Path.home()/'.cache/cyclope-validation'/folder/(name+'-'+r['SHA256_RAW']+'.raw.gz')).read_bytes())
  assert hashlib.sha256(raw).hexdigest()==r['SHA256_RAW']
 assert name in ('RetourH227','DirectV1','DirectV2','DirectC22','RetourV1','RetourC22','RetourV2')
 net=Path('../271-banc' if name.startswith('Retour') else '../256-regulation',name+'.cir').read_bytes()
 if p.suffix=='.raw':assert p.with_suffix('.cir').read_bytes()==net
 else:assert hashlib.sha256(net).hexdigest()==r['SHA256_CIR']
 data[name]=decode(name,raw,net)
def matrix(net,step):
 return {r['Port']:r for r in read('../269-supervision/J-'+net+'-'+step+'-Z.csv')}
bands=[(410,450),(450,550),(550,600),(600,603),(603,650),(650,700),(700,703),(703,799)]
tab=[];check=[];gains=[];cross=[];events=[]
for key,(t,y,sha) in data.items():
 if t[-1]<390:continue
 net=Path('../250-temoin-u3' if key=='Direct' else '../271-banc' if key.startswith('Retour') else '../256-regulation',key+'.cir').read_text()
 assert hashlib.sha256(net.encode()).hexdigest()==sha
 l,r=map(float,re.search(r'LU3U4 out radio ([\d.]+)n Rser=([\d.]+)',net).groups())
 u=y['V(out)'];w=y['V(radio)'];ib=-y['I(Vsys)'];h=np.diff(t)
 def filt(v,tau):
  b=h/tau;a=-np.expm1(-b)
  d=a*v[:-1]+(1-a/b)*np.diff(v)
  f=np.empty_like(t);f[0]=v[0]
  for j,(z,q) in enumerate(zip(1-a,d)):f[j+1]=z*f[j]+q
  return f
 il=filt((u-w)/r,l*.001/r)
 def load(tag,v):
  a=re.search(r'^V'+tag+r' \w+ 0 PWL\(([^)]+)\)',net,re.M)[1].replace('u','').split()
  return np.interp(t,*np.array(a,float).reshape(-1,2).T)*np.clip(v/2.8,0,1)
 aux=load('aux',u);ir=load('rf',w)
 cr=[float(c)*.001 for c in re.findall(r'^C\d+ radio 0 (\d+)n Rser=20m$',net,re.M)]
 assert len(cr)==4
 q=sum(c*filt(w,c*.02) for c in cr)
 def cut(a,b,s):
  arr=np.atleast_2d(s);i,j=np.searchsorted(t,[a,b])
  return np.array([np.r_[np.interp(a,t,x),x[i:j],np.interp(b,t,x)] for x in arr])
 for a,b in bands:
  if t[-1]<b:continue
  x,i,rf,c=cut(a,b,[t,il,ir,q])
  residual=np.trapezoid(i-rf,x)-(c[-1]-c[0])
  rms=np.sqrt(np.sum(np.diff(x)*(i[:-1]**2+i[:-1]*i[1:]+i[1:]**2)/3)/(b-a))
  check.append([key,a,b,r,i.min(),i.max(),rms,r*rms**2*1e3,residual*1e3,residual*1e3/(b-a),sha])
 for mesh,sv,sg in [('fin','0.11','0.14'),('large','0.16','0.20')]:
  v,g=matrix('V33',sv),matrix('GND',sg)
  for part in ('U81','U56','U301'):
   def z(f,p):return float(f[part][p])*.0011965
   zr=z(v,'radio')+z(g,'radio');zb=z(g,'buck')
   for dest in ('local','coeur','U95','U96','U97'):
    za=0 if dest=='local' else z(v,dest)+z(g,dest)
    if dest!="local":
     assert g[dest]["Moins"] in ("U1.41","U3.8")
     if g[dest]["Moins"]=="U1.41":za-=zb
    gains.append([key,mesh,part,dest,1000*zr,1000*zb,1000*za])
    local=u-zr*il-zb*ib-za*aux
    if part=="U81" and dest=="coeur" and mesh=="fin":
     for signal,value,ref in [("U81",local,3.15),("U4",w,3.15),("PG",y["V(pg)"],2.)]:
      edges=np.flatnonzero((value[:-1]<ref)&(value[1:]>=ref))
      if not len(edges):continue
      j=edges[0];time=t[j]+(ref-value[j])*h[j]/(value[j+1]-value[j])
      cross.append([key,signal,ref,time,len(edges),t[-1]])
      if signal=="U81":
       for method,y0 in [("complet",local),("sans_amont",u-zr*il-za*aux),("sortie",u)]:
        changes=np.flatnonzero((y0[:-1]>=ref)!=(y0[1:]>=ref))
        for c1,c2 in zip(changes, list(changes[1:])+[len(t)-1]):
         ti=t[c1]+(ref-y0[c1])*h[c1]/(y0[c1+1]-y0[c1])
         tf=t[c2]+(ref-y0[c2])*h[c2]/(y0[c2+1]-y0[c2]) if c2<len(t)-1 else None
         window=y0[c1+1:c2+1]
         events.append([key,method,ti,tf,1 if y0[c1+1]>=ref else 0,None if tf is None else 1000*(tf-ti),1000*(min(window)-ref),1000*(max(window)-ref)])
    for a,b in bands:
     if t[-1]<b:continue
     x,p,s=cut(a,b,[t,local,u]);j=p.argmin()
     tab.append([key,mesh,part,dest,a,b,p[j],x[j],p.max(),1000*(s[j]-p[j]),1000*(p[j]-3.15) if part=='U81' else None])
assert max(abs(r[-2]) for r in check)<.02
assert abs(next(r[7] for r in check if r[0]=='Direct' and r[1]==650)*.05-float(read('../266-energie/Port.csv')[-3]['Rliaison_uJ']))<.0001
save('Liaison','Banc Debut_us Fin_us R_ohm Min_A Max_A RMS_A P_mW Residuel_nC Imoy_res_mA SHA256_CIR',check)
save('Gains','Banc Maille Circuit Aux Radio_mOhm Source_mOhm Aux_mOhm',gains)
save('Local','Banc Maille Circuit Aux Debut_us Fin_us Vmin_V Tmin_us Vmax_V Chute_mV Marge81_mV',tab)
for k in data:
 for a in [410,550]:
  sub=[r for r in tab if r[0]==k and r[2]=='U81' and r[4]>=a]
  if sub:print(min(sub,key=lambda r:r[6]))
print('residuel mA',max(abs(r[-2]) for r in check))
summary=[]
for k in data:
 for a,b in bands:
  sel=[r for r in tab if r[0]==k and r[2]=='U81' and r[4]==a]
  if not sel:continue
  assert len(sel)==10
  best=max(sel,key=lambda r:r[6]);worst=min(sel,key=lambda r:r[6])
  summary.append([k,a,b,worst[1],worst[3],worst[6],worst[7],worst[-1],best[-1]])
save('Superviseur','Banc Debut_us Fin_us Maille Aux Vmin_V Tmin_us GardeMin_mV GardeMax_mV',summary)
save('Franchissements','Banc Point Seuil_V Premier_us Nombre Fin_lue_us',cross)
save('Passages','Banc Mode Debut_us Fin_us Haut Duree_ns Min_mV Max_mV',events)
