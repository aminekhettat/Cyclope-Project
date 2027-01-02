"""Sensibilité aux hypothèses sur la bande utile et le couplage des champs."""
from matrices import *
from itertools import product
src=Path('spectre.py').read_text()
exec(src[:src.index('for name,fab,bias')])
for fab,mut in product(('J','P'),[True,False]):
 L=load('LH227',refs)+np.diag([.5]*7+[0]*5)
 if not mut:L=np.diag(np.diag(L))
 R=np.diag([.02]*7+[0]*5);R[7:,7:]=load('RH227'+fab,ports[1:])
 C=.5*np.array([100,1000,100,100,100,100,100])
 for n in (1,3,5,8,12):
  h=np.arange(1,n+1);s=2j*np.pi*h[:,None,None]/T
  Z=R+s*L+np.diag(np.r_[1/C,np.zeros(5)])/s
  P=np.linalg.inv(A@np.linalg.inv(Z)@A.T)
  for tr in (.5,3):
   I=amp*3/T*np.sinc(h*3/T)*np.sinc(h*tr/T)*np.exp(-2j*np.pi*h*(1+(3+tr)/2)/T)
   b=1000*wave(P[:,:,5]*I[:,None],8192)
   for port in ['io','U161','U96']:
    x=b[:,ports.index(port)]
    rows.append([fab,int(mut),24*n,tr,port,x.max(),x.min(),np.ptp(x),np.sqrt(np.mean(x*x))])
save('Bande','Fab Mutuelles MHz Front_ns Port Pic_mV Creux_mV Cac_mV Eff_mV',rows)
series=read('Couplage.csv');res=[]
for name,port,tr in product(('H227','V1','V2','C161'),ports,[.5,1,2,3]):
 t=[r for r in series if r['Carte']==name and r['Port']==port and float(r['Front_ns'])==tr]
 assert len(t)==30
 v=[float(r['Cac_mV']) for r in t]
 res.append([name,port,tr,min(v),max(v),max(abs(float(r['Ecart_Cac_mV'])) for r in t)])
save('Plage','Carte Port Front_ns Cac_min_mV Cac_max_mV Ecart_max_mV',res)
