"""Impédances signées de H232 et courants temporels du banc H271."""
import ast,csv,numpy as np,gzip,io,hashlib
from pathlib import Path
from scipy.spatial import ConvexHull
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(r)
src=Path('../232-courant/thermique.py').read_text()
exec(src[src.index('def arrays'):src.index('fab=sys.argv')])
meta,=read('Trace')
assert hashlib.sha256(Path('../271-banc/RetourH227.cir').read_bytes()).hexdigest()==meta['SHA256_CIR']
raw=gzip.decompress((Path.home()/'.cache/cyclope-validation/H281'/(meta['SHA256_CSV']+'.csv.gz')).read_bytes())
assert hashlib.sha256(raw).hexdigest()==meta['SHA256_CSV']
t,i,s,a,u4,u3=np.loadtxt(io.BytesIO(raw),delimiter=';',skiprows=1).T
assert t[0]==550 and t[-1]>=603 and len(t)==int(meta['Points']) and min(np.diff(t))>0
ref={(float(r['Debut_us']),float(r['Fin_us'])):r for r in read('../279-dynamique/Liaison') if r['Banc']=='RetourH227'}
passage={(r['Hypothese'],r['Net']):float(r['Continu_mil2']) for r in read('../232-courant/Passages') if r['Port']=='radio'}
def model(f,n):
 base='../232-courant/'+f+'-'+n+('-0.11-' if n=='V33' else '-0.14-')
 z=read(base+'Z');vs=read(base+'Tubes')
 keys=[r['Port'] for r in z]
 R=np.array([[float(r[p]) for p in keys] for r in z])*1.1965
 assert max(abs(R-R.T).flat)<1e-6
 count=len(vs)//len(keys)
 assert count==(28 if n=='V33' else 84)*3
 for j,row in enumerate(vs):
  assert row['Port']==keys[j//count] and int(row['Index'])*3+int(row['Etage'])==j%count
  assert [row[p] for p in ('X_mm','Y_mm','R_mOhm')]==[vs[j%count][p] for p in ('X_mm','Y_mm','R_mOhm')]
 tube=np.array([float(r['I_par_A']) for r in vs]).reshape(len(keys),count)
 rt=np.array([float(r['R_mOhm']) for r in vs[:count]])*1.1965
 def vectors(dest):
  M=np.zeros((3,len(keys)))
  M[0,keys.index('radio')]=1
  if dest!='local':M[2,keys.index(dest)]=1
  if n=='GND':
   M[1,keys.index('buck')]=1
   if dest.startswith('U'):
    assert z[keys.index(dest)]['Moins']=='U1.41'
    M[2,keys.index('buck')]=-1
  return M@R@M.T,M@tube,rt,vs[:count]
 return vectors
models={(f,n):model(f,n) for f in 'JP' for n in ('V33','GND')}
def duration(y,x,threshold):
 h=np.diff(x);lo=np.minimum(y[1:],y[:-1]);hi=np.maximum(y[1:],y[:-1])
 prop=np.divide(hi-threshold,hi-lo,out=(hi>threshold).astype(float),where=hi>lo)
 return h@np.clip(prop,0,1)
def moments(x,A):
 # Intégration exacte de produits d'interpolants linéaires.
 h=np.diff(x)/(6*(x[-1]-x[0]))
 lo=A[:-1];hi=A[1:]
 return (lo.T*h)@(2*lo+hi)+(hi.T*h)@(lo+2*hi)
rows=[];vias=[];marges=[];bilans=[]
for start,end in [(550,600),(600,603),(603,610),(600,610),(600,625),(600,650),(650,700),(600,700),(700,703),(703,799)]:
 if end>t[-1]:continue
 x=np.r_[start,t[(t>start)&(t<end)],end]
 A=np.stack([np.interp(x,t,z) for z in (i,s,a)],axis=1)
 B=moments(x,A)
 rms=B[0,0]**.5
 if (start,end) in ref:assert abs(rms-float(ref[start,end]['RMS_A']))<1e-9
 # Tout maximum d'une fonction linéaire des courants est atteint sur l'enveloppe convexe.
 dims=[k for k in range(3) if np.ptp(A[:,k])>1e-12]
 corners=ConvexHull(A[:,dims]).vertices if len(dims)>=2 else np.arange(len(A))
 for f in 'JP':
  for n in ('V33','GND'):
   sec=passage[f,n]
   lim,mg,cl=ipc(sec,rms)
   marges.append([start,end,f,n,sec,rms,A[:,0].max(),lim,mg,cl,duration(A[:,0],x,lim),duration(A[:,0],x,.355),pulse(rms,sec,(end-start)*.001)])
  for dest in ['local','coeur','U95','U96','U97']:
   drops=[];power=[]
   for n in ('V33','GND'):
    R,T,rt,vs=models[f,n](dest)
    drop=A@R[:,0]
    drops.append(drop)
    heat=np.sum(B*R)
    power.append(heat)
    tube_rms2=np.einsum('ij,ij->j',T,B@T)
    tube_power=tube_rms2*rt
    peaks=np.max(abs(A[corners]@T),axis=0)
    assert 0<sum(tube_power)<heat
    for mode,j in [('eff',tube_rms2.argmax()),('pic',peaks.argmax())]:
     z=vs[j];wave=A@T[:,j]
     assert abs(max(abs(wave))-peaks[j])<1e-9
     sec=float(z['Perimetre_mm'])*.60*.015/.0254**2
     v=tube_rms2[j]**.5
     vias.append([start,end,f,dest,n,mode,z['Index'],z['Etage'],z['X_mm'],z['Y_mm'],sec,v,peaks[j],x[abs(wave).argmax()],tube_power[j],sum(tube_power),pulse(v,sec,(end-start)*.001)])
    rows.append([start,end,f,dest,n,R[0,0],drop.min(),drop.max(),heat,sum(tube_power),heat-sum(tube_power)])
   total=sum(drops);j=total.argmax()
   bilans.append([start,end,f,dest,x[j],*A[j],drops[0][j],drops[1][j],total[j],*power,sum(power)])
save('Passages','De_us A_us Cuivre Net Section_mil2 RMS_A Pic_A I10_A Marge_A Classe_K Temps_I10_us Temps_355_us DeltaT_adia_K',marges)
save('Tubes','De_us A_us Cuivre Aux Net Critere Index Etage X_mm Y_mm Section_mil2 RMS_A Pic_A Tpic_us P_section_mW P_tubes_mW DeltaT_adia_K',vias)
save('Pertes','De_us A_us Cuivre Aux Net Rradio_mOhm Min_mV Max_mV Ensemble_mW Tubes_mW Feuilles_mW',rows)
save('Boucle','De_us A_us Cuivre Aux T_us Radio_A Source_A Aux_A Aller_mV Retour_mV Somme_mV P_V33_mW P_GND_mW P_total_mW',bilans)
print(len(marges),len(vias),len(rows),len(bilans))
