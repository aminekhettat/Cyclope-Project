"""Relecture numérique avec validation de la réponse RC à une rampe de 200 µs."""
from pathlib import Path
import math,csv,hashlib,re
log=Path('Diviseurs.txt').read_text()
assert log.startswith(hashlib.sha256(Path('Diviseurs.cir').read_bytes()).hexdigest())
assert 'Total elapsed time:' in log and not re.search('ERROR|FAIL|WARNING',log,re.I)
vals={m[1]:float(m[2]) for m in re.finditer(r'^([wfs]\w+): .*?=([-+.0-9eE]+)',log,re.M)}
assert len(vals)==162
out=[]
with open('Cas.csv') as f:
 for r in csv.DictReader(f,delimiter=';'):
  mode=r['Mode'];rail=float(r['Rail_V']);tol=float(r['Tolerance'])
  v=rail*(1+tol)/2
  tau=5000*(1-tol**2)*(1e-7 if r['C']=='100n' else 1e-11)
  def result(t):
   if mode=='actif':return v
   if t<=0:return 0
   return v*(1-tau/.0002*(-math.expm1(-.0002/tau))*math.exp(-(t-.0002)/tau))
  delay={'actif':0,'tot':.001,'differe':.007}[mode]
  w,y,s=[vals[p+r['Cas']] for p in 'wfs']
  err=max(abs(x-result(t)) for x,t in [(w,.005-delay),(y,.012-delay),(s,.0007)])
  assert err<.00001,(r,err)
  settle=-tau*math.log(.0025/v)
  out.append([*r.values(),w,y,s,round(err*1e6,5),int(result(.005-delay)>1.4+1e-8),round(1000*(2*v-rail),3),round(1000*(2*s-rail),3),round(settle*1e6,3)])
assert len(out)==54
with open('Mesures.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Cas Mode Rail_V Tol C Pic_5ms_V Fin_V Lecture_500us_V Ecart_modele_uV Zone_interdite Erreur_DC_mV Erreur_500us_mV Etablissement_echelon_5mV_us'.split());w.writerows(out)
for mode in ['actif','tot','differe']:
 print(mode,sum(x[9] for x in out if x[1]==mode))
print(max(x[8] for x in out),max(x[-1] for x in out))
with open('Decisions.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Rail_mV Tol Erreur_ADC_mV Estimation_mV Passe_5mV Intervalle_min_mV Intervalle_max_mV Passe_intervalle'.split())
 for rail in [2690,2716,2721,2800,2879,2884,2910]:
  for tol in [-.01,0,.01]:
   for e in [-10,0,10]:
    x=rail*(1+tol)+2*e
    lo=(x-20)/1.01;hi=(x+20)/.99
    assert lo-1e-8<=rail<=hi+1e-8
    w.writerow([rail,tol,e,round(x,3),int(2721<=x<=2879),round(lo,3),round(hi,3),int(lo>=2716 and hi<=2884)])
