"""Impulsion finie à l’entrée U3 en nH, ns, nF, sans limitation de VIN."""
from pathlib import Path
src=Path('../248-commutation/sensibilite.py').read_text()
exec(src[:src.index(' x=np.zeros(10)')].replace('def run(name,amp,tr,cp,refine):','def coefficients(name,cp):')+' return M,H\n')
def solve(name,cp,tr,dt):
 M,H=coefficients(name,cp*.001)
 # Réponse à une montée de 1 A. Un deuxième front retardé est soustrait.
 n=round(400/dt);rise=round(tr/dt)
 assert abs(rise*dt-tr)<1e-10
 F=expm(M*dt)
 def advance(x,n):
  v=np.empty((10,n+1));v[:,0]=x
  j=1;G=F
  while j<=n:
   k=min(j,n+1-j)
   v[:,j:j+k]=G@v[:,:k]
   j*=2;G=G@G
  return v
 x=np.zeros(10);x[8]=1/tr
 u=advance(x,rise);y=u[:,-1].copy();y[8]=0
 v=advance(y,n-rise)
 assert abs(v[9,-1]-1)<1e-7
 if not cp:assert max(abs(v[:4].sum(axis=0)-1))<1e-6
 # Valeurs à gauche et à droite des changements de pente, y compris sans Cport.
 plus=np.r_[H@u[:,:-1],H@v]
 minus=plus.copy();minus[0]=0;minus[rise]=H@u[:,-1]
 results=[]
 for width in [20,40,80,120,160,200]:
  w=round(width/dt)
  def pulse(a):
   b=a.copy();b[w:]-=a[:-w]
   return b
  a,b=pulse(plus),pulse(minus)
  low=np.minimum(a,b);high=np.maximum(a,b)
  results.append((width,low.min(),high.max(),low.argmin()*dt,high.argmax()*dt))
 return results
if __name__=='__main__':
 amp=read('../248-commutation/U3H227-Flux.csv')[0]
 amp=float(amp['Iport_debut_A'])-float(amp['Iport_fin_A'])
 rows=[];ctrl=[];net=['* H273 input pulse, volts with respect to U3.8','.options plotwinsize=0 reltol=1e-5 numdgt=12 method=trap']
 for board in ('H227','V1','V2'):
  p='../248-commutation/U3'+board
  for cp in (0,10,50,100,500):
   for tr in (.125,.5,1.,2.,5.,10.,20.):
    for a,b in zip(solve(p,cp,tr,.005),solve(p,cp,tr,.0025)):
     width,lo,hi,tlo,thi=b
     err=amp*max(abs(a[1]-lo),abs(a[2]-hi))
     for vs in (3.2,3.32,4.4):
      mn=vs+lo*amp;mx=vs+hi*amp
      rows.append([board,cp,tr,width,amp,vs,mn,mx,tlo,thi,err,min(mn-1.8,5.5-mx),min(mn+.3,6-mx),min((vs-1.8)/-lo,(5.5-vs)/hi)])
     if width==80 and cp in (10,100) and tr in (2.,5.):
      i=str(len(ctrl));pin='v'+i
      net.extend([f'Vs{i} s{i} 0 3.32',f'Ip{i} {pin} 0 PWL(0 0 1n 0 {1+tr}n {amp} 81n {amp} {81+tr}n 0)',f'Cp{i} {pin} 0 {cp}p'])
      for line in Path(p+'.cir').read_text().splitlines():
       if not line.startswith(('Lsrc ','C7 ','LC7 ','C5 ','LC5 ','C6 ','LC6 ','KC5_','KC6_')):continue
       r=line.split();r[0]+='b'+i
       for j in (1,2):
        if r[j]!='0':r[j]={'src':'s'+i,'vin':pin}.get(r[j],r[j]+'b'+i)
       net.append(' '.join(r))
      net.extend([f'.save V({pin})',f'.meas tran pic{i}min MIN V({pin}) FROM 1n TO 401n',f'.meas tran pic{i}max MAX V({pin}) FROM 1n TO 401n'])
      ctrl.append([i,board,cp,tr,3.32+lo*amp,3.32+hi*amp])
 assert len(ctrl)==12 and len(rows)==1890
 for n,header,data in [('Impulsions','Carte Cport_pF Front_ns Ecart_fronts_ns Amplitude_A Source_V Min_V Max_V Tmin_ns Tmax_ns Ecart_V Garde_demarrage_V Garde_absolue_V Courant_limite_A',rows),('Attendus','Id Carte Cport_pF Front_ns Min_V Max_V',ctrl)]:
  with open(n+'.csv','w') as f:
   w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(header.split());w.writerows(data)
 net.extend(['.tran 0 402n 0 10p','.end'])
 dest=Path('Front.cir');text='\n'.join(net)+'\n'
 if dest.exists():assert dest.read_text()==text
 else:dest.write_text(text)
 print(len(rows),max(r[10] for r in rows))
