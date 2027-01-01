"""Relecture numérique avec validation de la réponse RC à une rampe de 200 µs."""
from pathlib import Path
import math,csv,hashlib,re
log=Path('Ratio.txt').read_text()
assert log.startswith(hashlib.sha256(Path('Ratio.cir').read_bytes()).hexdigest())
assert 'Total elapsed time:' in log and not re.search('ERROR|FAIL|WARNING',log,re.I)
vals={m[1]:float(m[2]) for m in re.finditer(r'^([wfs]\w+): .*?=([-+.0-9eE]+)',log,re.M)}
assert len(vals)==162
out=[]
with open('CasRatio.csv') as f:
 for r in csv.DictReader(f,delimiter=';'):
  mode=r['Mode'];rail=float(r['Rail_V']);tol=float(r['Tolerance'])
  hi=24900*(1-tol);lo=10000*(1+tol);v=rail*lo/(lo+hi)
  tau=hi*lo/(hi+lo)*(1e-7 if r['C']=='100n' else 1e-11)
  def result(t):
   if mode=='actif':return v
   if t<=0:return 0
   return v*(1-tau/.0002*(-math.expm1(-.0002/tau))*math.exp(-(t-.0002)/tau))
  delay={'actif':0,'tot':.001,'differe':.007}[mode]
  w,y,s=[vals[p+r['Cas']] for p in 'wfs']
  err=max(abs(x-result(t)) for x,t in [(w,.005-delay),(y,.012-delay),(s,.0007)])
  assert err<.00001,(r,err)
  settle=-tau*math.log(.005/3.49/v)
  out.append([*r.values(),w,y,s,round(err*1e6,5),int(result(.005-delay)>1.4+1e-8),round(1000*(3.49*v-rail),3),round(1000*(3.49*s-rail),3),round(settle*1e6,3)])
assert len(out)==54
with open('Ratio.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Cas Mode Rail_V Tol C Pic_5ms_V Fin_V Lecture_500us_V Ecart_modele_uV Zone_interdite Erreur_DC_mV Erreur_500us_mV Etablissement_echelon_5mV_us'.split());w.writerows(out)
for mode in ['actif','tot','differe']:
 print(mode,sum(x[9] for x in out if x[1]==mode))
print(max(x[8] for x in out),max(x[-1] for x in out))
assert max(x[5] for x in out)<.87
with open('Seuils.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Cas Haut_ohm Bas_ohm Tolerance Attenuation Erreur_ADC_mV Seuil_bas_mV Seuil_haut_mV Pic_ADC_2884_mV Pic_ADC_3000_mV Courant_2800_uA'.split())
 for label,hi,lo,tol,att,err in [('H164',10000,10000,.01,2,10),('Precision',10000,10000,.001,2,10),('Ratio',24900,10000,.001,1,6)]:
  def gain(t):return lo*(1+t)/(lo*(1+t)+hi*(1-t))
  w.writerow([label,hi,lo,tol,att,err,math.ceil((2716*gain(tol)+err)/gain(0)),math.floor((2884*gain(-tol)-err)/gain(0)),round(2884*gain(tol),4),round(3000*gain(tol),4),round(2800e3/(hi+lo),4)])
