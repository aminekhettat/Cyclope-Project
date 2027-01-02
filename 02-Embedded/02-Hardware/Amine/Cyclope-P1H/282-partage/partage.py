"""Rejeu des courants signés aux bornes des composants. Les temps sont en µs."""
from pathlib import Path
import numpy as np,io,gzip,hashlib,csv,re,sys
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(r)
trace,=read('Trace')
b=gzip.decompress((Path.home()/'.cache/cyclope-validation/H282'/(trace['SHA256_CSV']+'.csv.gz')).read_bytes())
assert hashlib.sha256(b).hexdigest()==trace['SHA256_CSV']
net=Path('../271-banc/RetourH227.cir').read_text()
assert hashlib.sha256(net.encode()).hexdigest()==trace['SHA256_CIR']
d=dict(zip(b.decode().splitlines()[0].split(';'),np.loadtxt(io.BytesIO(b),delimiter=';',skiprows=1).T))
t=d['us'];assert len(t)==int(trace['Points']) and min(np.diff(t))>0
caps={n:({'vin':'VIN','radio':'U4','out':'U3'}[v],float(c)*.001) for n,v,c in re.findall(r'^(C\d+) (\w+) 0 (\d+)n Rser=20m$',net,re.M)}
assert len(caps)==11
def bins(x):
 j=np.searchsorted(t,x,side='right')-1
 j=np.clip(j,0,len(t)-2)
 out={}
 for name in ['radio','liaison','aux','buck',*caps]:
  v=d[name];h=x-t[j];dt=np.diff(t)
  if name in caps:
   node,c=caps[name]
   # Compléter dans chaque pas la réponse RC à une rampe de tension.
   tau=.02*c
   slope=np.diff(d[node])[j]/dt[j]
   current=v[j]+(c*slope-v[j])*(-np.expm1(-h/tau))
   charge=c*(d[node][j]+h*slope-.02*current)
  else:
   Q=np.r_[0,np.cumsum(.5*dt*(v[1:]+v[:-1]))]
   charge=Q[j]+h*(v[j]+.5*h*np.diff(v)[j]/dt[j])
  out[name]=np.diff(charge)/np.diff(x)
 return out
def ports(f,n,step):
 stem=f+'-'+n+'-'+step+'-'
 mat=read(stem+'Z');keys=[p['Port'] for p in mat];via=read(stem+'Tubes')
 old=read('../232-courant/'+stem+'Z') if Path('../232-courant/'+stem+'Z.csv').is_file() else read('../269-supervision/'+stem+'Z')
 common=set(keys)&{p['Port'] for p in old}
 err=max(abs(float(a[k])-float(mat[keys.index(a['Port'])][k])) for a in old if a['Port'] in common for k in common)
 prev={a['Port']:a for a in old}
 labels=sorted(common)
 delta=np.array([[float(prev[w][k])-float(mat[keys.index(w)][k]) for k in labels] for w in labels])
 print(stem,err,np.linalg.eigvalsh(delta)[0],flush=True)
 save(stem+'Comparaison','Plus Moins Avant_mOhm Apres_mOhm Diminution_mOhm',[[w,k,prev[w][k],mat[keys.index(w)][k],delta[j,l]] for j,w in enumerate(labels) for l,k in enumerate(labels)])
 assert np.linalg.eigvalsh(delta)[0]>-1e-6 and max(float(a['Residuel_A']) for a in mat)<1e-7
 count=len(via)//len(keys)
 assert count==(28 if n=='V33' else 84)*3
 for j,row in enumerate(via):
  assert row['Port']==keys[j//count] and int(row['Index'])*3+int(row['Etage'])==j%count
  assert [row[p] for p in ('X_mm','Y_mm','R_mOhm')]==[via[j%count][p] for p in ('X_mm','Y_mm','R_mOhm')]
 R=1.1965*np.array([[float(a[k]) for k in keys] for a in mat])
 T=np.array([float(a['I_par_A']) for a in via]).reshape(len(keys),count)
 rt=np.array([float(a['R_mOhm']) for a in via[:count]])*1.1965
 if n=='V33':
  k=next(j for j,r in enumerate(via[:count]) if abs(float(r['X_mm'])-115.15)<1e-5 and abs(float(r['Y_mm'])-80.9)<1e-5 and int(r['Etage'])==1)
  for label,v in zip(keys,T[:,k]):assert abs(v-(label not in ('C8','C9')))<1e-6
  assert np.max(abs(T[:,k-1]-T[:,k]))<1e-6
 else:k=None
 return keys,via[:count],R,T,rt,k,err
def run(f,mesh,sv,sg):
 p={n:ports(f,n,h) for n,h in [('V33',sv),('GND',sg)]}
 tab=[];ctrl=[];bilan=[]
 for start,end in [(550,600),(600,603),(603,610),(600,610),(610,625),(625,650),(650,700),(600,700),(700,703),(703,799)]:
  if end>t[-1]:continue
  for ns in [25,100,500]:
   x=np.linspace(start,end,round((end-start)*1000/ns)+1)
   z=bins(x)
   check=z['radio']+sum(z[tag] for tag,(node,c) in caps.items() if node=='U4')-z['liaison']
   ctrl.append([start,end,ns,max(abs(check)),np.sqrt(np.mean(check**2)),check.mean(),p['V33'][-1],p['GND'][-1]])
   for dest in ['local','coeur','U95','U96','U97']:
    drops=[];heat=[]
    for n,(keys,meta,R,T,rt,k,err) in p.items():
     I=np.zeros((len(x)-1,len(keys)))
     for j,key in enumerate(keys):
      if key in z:I[:,j]=z[key]
     if dest!='local':
      I[:,keys.index(dest)]+=z['aux']
      if n=='GND' and dest.startswith('U'):I[:,keys.index('buck')]-=z['aux']
     B=(I.T@I)/len(I)
     loss=np.sum(B*R)
     heat.append(loss)
     drops.append(I@R[:,keys.index('radio')])
     currents=I@T
     rms=np.sqrt((currents**2).mean(axis=0))
     assert abs((rms**2)@rt-np.sum(B*((T*rt)@T.T)))<1e-8
     assert (rms**2)@rt<loss
     if k is not None:
      ref=z['liaison']+check+z['C10']+z['C11']+(z['aux'] if dest!='local' else 0)
      assert max(abs(ref-currents[:,k]))<1e-6
     indices=[('eff',rms.argmax()),('pic',abs(currents).max(axis=0).argmax())]
     if k is not None:indices.append(('depart',k))
     for why,j in indices:
      w=currents[:,j];idx=abs(w).argmax();v=meta[j]
      tab.append([start,end,ns,dest,n,why,v['Index'],v['Etage'],v['X_mm'],v['Y_mm'],w.mean(),rms[j],w[idx],x[idx],rt[j]*rms[j]**2,(rms**2)@rt,z['liaison'][idx],z['aux'][idx],z['C10'][idx]+z['C11'][idx],check[idx]])
    j=sum(drops).argmax()
    bilan.append([start,end,ns,dest,x[j],drops[0][j],drops[1][j],sum(drops)[j],*heat])
 suffix='-'+f+'-'+mesh
 save('Trous'+suffix,'Debut_us Fin_us Pas_ns Aux Net Type Index Etage X_mm Y_mm Moyen_A RMS_A PicSigne_A TdebutPic_us P_etage_mW P_tubes_mW Liaison_A AuxBanc_A C10_C11_A Residuel_A',tab)
 save('Controle'+suffix,'Debut_us Fin_us Pas_ns PicErreur_A RMSerreur_A MoyErreur_A EcartV33_mOhm EcartGND_mOhm',ctrl)
 save('Bilan'+suffix,'Debut_us Fin_us Pas_ns Aux Tdebut_us Aller_mV Retour_mV Somme_mV V33_mW GND_mW',bilan)
 print(f,mesh,len(tab),max(a[3] for a in ctrl))
for arg in sys.argv[1:]:
 f,mesh=arg.split('-')
 run(f,mesh,*(('0.11','0.14') if mesh=='fin' else ('0.16','0.20')))
