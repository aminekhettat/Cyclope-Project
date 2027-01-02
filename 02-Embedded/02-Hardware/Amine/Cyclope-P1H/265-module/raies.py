"""Fréquences du courant L1 et gain conditionnel entre J2 et le module."""
from reseau import *
import hashlib
src=Path('../250-temoin-u3/Direct.cir')
points=read('../254-bobine/Trace-650-700')
assert hashlib.sha256(src.read_bytes()).hexdigest()==points[0]['SHA256_initial']
t=np.array([float(r['us']) for r in points])
assert t[0]<650<t[1] and t[-2]<700<t[-1] and np.diff(t).min()>0
def spectral(col,step):
 y=np.interp(650+np.arange(int(50/step))*step,t,[float(r[col]) for r in points])
 w=np.hanning(len(y))
 return abs(np.fft.rfft(w*(y-y.mean())))*2/w.sum()
spec=[]
for col in ('I(L1)','I(Vsys)','V(vin)','V(out)','V(radio)'):
 a,b=spectral(col,.001),spectral(col,.0005)
 i=25+np.argmax(b[25:301])
 assert 25+np.argmax(a[25:301])==i
 spec.append([col,i/50,a[i],b[i],100*abs(a[i]/b[i]-1)])
save('Raies','Signal MHz A_1ns_SI A_05ns_SI Ecart_pct',spec)
print(spec)
freq=spec[0][1]
cir=['* H265 gain differentiel conditionnel entre J2 et le module','Vac j2 0 AC 1',f'.ac lin 3 {freq-.02:.6f}meg {freq+.02:.6f}meg']
rows=[]
for j,r in enumerate(read('Resonance')):
 flex,leg,cm,esl=map(float,list(r.values())[:4])
 R=2*flex*.001*1.17685
 s=2j*np.pi*freq*.001
 z=.02+esl*s+1/(cm*s)
 transfer=z/(z+R+2*leg*s)
 cir.extend([f'Lf{j} j2 m{j} {2*leg}n Rser={R}',f'Lc{j} m{j} c{j} {esl}n Rser=.02',f'Cm{j} c{j} 0 {cm}n',f'.meas AC nappe{j} FIND V(m{j}) AT={freq:.6f}Meg'])
 rows.append([j,flex,leg,cm,esl,freq,abs(transfer),np.angle(transfer,deg=True)])
Path('Nappe.cir').write_text('\n'.join(cir+['.end'])+'\n')
save('Transfert','Cas Flex_mOhm L_nH C_nF ESL_nH MHz Gain Phase_deg',rows)
print(min(r[-2] for r in rows),max(r[-2] for r in rows))
