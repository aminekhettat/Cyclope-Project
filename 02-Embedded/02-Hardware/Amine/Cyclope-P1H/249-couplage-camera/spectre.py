"""Excitation IaU161 du banc H236 limitée aux douze premières harmoniques."""
from matrices import *
from itertools import product
A=np.zeros((6,12))
A[0,0]=1;A[:,1:7]=np.eye(6);A[0,7:]=-1;A[1:,7:]=np.eye(5)
T=1000/24
src=next(r.split() for r in Path('../236-marge-io/CaptureJ.cir').read_text().splitlines() if r.startswith('IaU161 '))
assert src[5:8]==['1n','.5n','.5n'] and src[8]=='2.5n'
amp=float(src[4]);assert abs(float(src[-1][:-2])-T)<1e-8
rows=[];harm=[]
def load(file,keys):
 tab=read(file+'.csv')
 assert [list(t.values())[0] for t in tab]==keys
 return np.array([[float(r[k]) for k in keys] for r in tab])
def wave(c,N):
 y=np.zeros((N//2+1,6),complex);y[1:len(c)+1]=c
 return np.fft.irfft(y,axis=0,n=N)*N
for name,fab,bias,esr,esl in product(['H227','V1','V2','C161'],['J','P'],[.25,.5,1],[.005,.02,.05],[.25,.5,1]):
 if esr!=.02 and esl!=.5:continue
 geo='H227' if name=='H227' else 'V1'
 L=load('L'+geo,refs)+np.diag([esl]*7+[0]*5)
 R=np.diag([esr]*7+[0]*5);R[7:,7:]=load('R'+geo+fab,ports[1:])
 C=np.array([1000 if name=='V2' else 100,1000,100,100,100,100,1000 if name=='C161' else 100])*bias
 h=np.arange(1,13);s=2j*np.pi*h[:,None,None]/T
 Z=R+s*L+np.diag(np.r_[1/C,np.zeros(5)])/s
 Y=np.linalg.inv(Z)
 P=np.linalg.inv(A@Y@A.T)
 assert np.max(abs(P-P.transpose(0,2,1)))<1e-8
 for tr in [.5,1,2,3]:
  # Convolution d'un créneau de 3 ns et d'une fenêtre de largeur tr, à charge constante.
  I=amp*3/T*np.sinc(h*3/T)*np.sinc(h*tr/T)*np.exp(-2j*np.pi*h*(1+(3+tr)/2)/T)
  V=P[:,:,5]*I[:,None]
  currents=(Y@A.T@V[:,:,None])[:,:,0]
  assert np.max(abs(currents@A.T-I[:,None]*np.eye(6)[5]))<1e-10
  losses=2*np.real(np.sum(currents.conj()*(currents@R)))
  assert abs(losses-2*np.real(np.vdot(I,V[:,5])))<1e-11
  a=1000*wave(V,4096);b=1000*wave(V,8192)
  assert np.max(abs(np.mean(b**2,axis=0)-2e6*np.sum(abs(V)**2,axis=0)))<1e-7
  for i,port in enumerate(ports):
   rows.append([name,fab,bias,esr,esl,tr,port,np.max(b[:,i]),np.min(b[:,i]),np.ptp(b[:,i]),np.sqrt(np.mean(b[:,i]**2)),np.ptp(b[:,i])-np.ptp(a[:,i]),losses*1e6])
   if bias==.5 and esr==.02 and esl==.5 and tr==.5:
    for j in range(len(h)):
     harm.append([name,fab,port,24*h[j],2*abs(I[j])*1e3,abs(P[j,i,5]),np.angle(P[j,i,5],deg=True),2*abs(V[j,i])*1e3])
save('Couplage','Carte Fab Fraction ESR_ohm ESL_nH Front_ns Port Pic_mV Creux_mV Cac_mV Eff_mV Ecart_Cac_mV P_totale_uW',rows)
save('Harmoniques','Carte Fab Port MHz Icrete_mA Z_ohm Phase_deg Vcrete_mV',harm)
print(len(rows),max(r[-2] for r in rows))
