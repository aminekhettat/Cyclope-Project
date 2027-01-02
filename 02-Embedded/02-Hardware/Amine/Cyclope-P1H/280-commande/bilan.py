"""Lecture des tensions et contrôle de la précharge avant EN."""
from generer import *
import re,math
text=Path('Reprise.txt').read_text()
assert text.splitlines()[0]==hashlib.sha256(Path('Reprise.cir').read_bytes()).hexdigest()
assert 'Total elapsed time:' in text
values={(int(j),k):float(s.split('=')[-1].split()[0]) for j,k,s in re.findall(r'^m(\d+)_(\w+): (.*)$',text,re.M)}
assert len(values)==128 and all(math.isfinite(x) for x in values.values())
tab=[]
for r in read('Conditions.csv'):
 j=int(r['Cas']);init=float(r['Initial_V']);ci=float(r['C155_uF'])
 v,u,p,l,m,f,q,d=[values[j,k] for k in 'depart avant pic local vin fin alim inverse'.split()]
 print(j,*[round(x,5) for x in [v,u,p,m,q*1e6]])
 if init:assert abs(v-init)<.01
 assert abs(u)<.01
 if not float(r['Duree_us']):assert p<.1
 # Estimation haute de la charge disponible si on maintient VIN à 1,45 V.
 qres=ci*max(0,v-1.45)
 tab.append([*r.values(),v,u,p,l,m,f,q*1.e6,d,qres,int(p>.1),int(m<1.45)])
save('Mesures','Cas H278 Source C155_uF Initial_V Duree_us VINavant_V DVavant_V DVpic_V Localpic_V VINmin_V DVfin_V Qsource_uC EcartMax_V Reserve_uC Depasse100mV Sous145V',tab)
