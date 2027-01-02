"""Charge de la nappe et dispersion du découplage sur le seul courant d’horloge."""
from reseau import *
import re,hashlib
res=[]
for file in ('pilote/Module','Module'):
 text=Path(file+'.txt').read_text()
 assert text.splitlines()[0]==hashlib.sha256(Path(file+'.cir').read_bytes()).hexdigest() and 'Total elapsed time:' in text
 if file=='Module':assert 'WARNING' not in text
 vals={n:(10**(float(db)/20),float(ph),int(f)) for n,db,ph,f in re.findall(r'^(z\d+f\d+): .*?=\(([-.0-9]+)dB,([-.0-9]+)°\) at (\d+)$',text,re.M)}
 assert len(vals)==36
 for r in read('Attendus'):
  k=r['Mesure'];a,b,f=vals[k]
  assert f==int(r['MHz'])*1000000
  res.append([file,k,a,b,1e6*(a/float(r['Module_ohm'])-1),b-float(r['Phase_deg'])])
save('Verification','Banc Mesure Z_LT_ohm Phase_LT_deg Ecart_ppm Ecart_deg',res)
print('Ecart',max(abs(r[-2]) for r in res),max(abs(r[-1]) for r in res),flush=True)
assert max(abs(r[-2]) for r in res)<.1 and max(abs(r[-1]) for r in res)<.00001
rows=[];bande=[]
def wave(c,N):
 y=np.zeros((N//2+1,4),complex);y[1:len(c)+1]=c
 return np.fft.irfft(y,axis=0,n=N)*N*1000
old=read('../249-couplage-camera/Couplage')
for name,fab,bias,flex,leg,cm,esl,clk in itertools.product(('H227','V1','V2'),'JP',(.5,1.),(10,20),(5,25),(100,1000),(.25,.5,1.),(20,24)):
 model=board(name,fab,bias)
 t=1000/clk;h=np.arange(1,13)
 z=solve(model,h*clk,flex,leg,cm,esl)
 for tr in (.5,3):
  amp=2.8*(16+30)*1e-3/3
  current=amp*3/t*np.sinc(h*3/t)*np.sinc(h*tr/t)*np.exp(-2j*np.pi*h*(1+(3+tr)/2)/t)
  v=z*current[:,None]
  w=wave(v,4096);p=np.ptp(w,axis=0)
  assert np.max(abs(np.mean(w*w,axis=0)-2e6*np.sum(abs(v)**2,axis=0)))<1e-7
  if clk==24:
   ref,=[r for r in old if [r[k] for k in ('Carte','Fab','Fraction','ESR_ohm','ESL_nH','Front_ns','Port')]==[name,fab,format(bias,'g'),'0.02','0.5',format(tr,'g'),'io']]
   assert abs(p[0]-float(ref['Cac_mV'])+float(ref['Ecart_Cac_mV']))<1e-7
  key=[name,fab,bias,flex,leg,cm,esl,clk,tr]
  rows.append([*key,*p,max(w[:,2]),min(w[:,2]),np.sqrt(np.mean(w[:,2]**2))])
  if key[:7]==['H227','J',.5,20,5,100,.5] and tr==.5:
   for j in (1,5,10,12):
    bande.append([clk,j,clk*j,*np.ptp(wave(v[:j],8192),axis=0)])
save('Spectre','Carte Fab Fraction Flex_mOhm L_branche_nH Module_nF ESL_module_nH MHz Front_ns J2_vide_mV J2_charge_mV Module_mV U161_mV Pic_module_mV Creux_module_mV Eff_module_mV',rows)
save('Bande','MHz H Max_MHz Vide_mV J2_mV Module_mV U161_mV',bande)
summary=[]
for name,clk,tr in itertools.product(('H227','V1','V2'),(20,24),(.5,3)):
 a=np.array([r[9:] for r in rows if r[0]==name and r[7:9]==[clk,tr]])
 assert len(a)==96
 summary.append([name,clk,tr,len(a),min(a[:,1]),max(a[:,1]),min(a[:,2]),max(a[:,2]),max(a[:,4]),max(a[:,3])])
save('Bilan','Carte MHz Front_ns Cas J2_min_mV J2_max_mV Module_min_mV Module_max_mV Pic_max_mV U161_max_mV',summary)
