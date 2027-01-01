"""Rejeu indépendant des deux bancs. Grandeurs SI sauf colonnes explicites."""
from pathlib import Path
import csv,sys,math,itertools
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def read(p):
 with open(p+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
def run(n,count):
 s=Path(n+'H79.log').read_text().lower()
 assert 'total elapsed time' in s and not any(k in s for k in ('warning:', 'failed','error:'))
 return lire(n+'H79',count)
stat=run('seuil',40)
for x in stat:
 d=float(x['err'])*float(x['dir']);h=12100*(1+d);l=1200*(1-d)
 v=.405*(1+.02*float(x['k']))
 for col,f in [('fall',1),('rise',1.03)]:
  assert abs(x[col]-(v*f*(1+h/l)+float(x['leak'])*h))<1e-6
 x['ok']=4.35<=x['fall']<=x['rise']<=4.75
save('statique',stat)
for e in [.001,.00325,.0035,.004,.005]:
 g=[x for x in stat if float(x['err'])==e];assert len(g)==8
 print(e,min(x['fall'] for x in g),max(x['rise'] for x in g),sum(x['ok'] for x in g))
 assert all(x['ok'] for x in g)==(e<=.0035)
def constants(h,l,d):
 r=1/(1/(h+l)+1/(34900*(1+d))+1/(44800*(1+d)))
 return r,25e-9*l/(h+l)*r,.405*.98*.95*(1+h/l)-25e-9*h
h,l=12100*.9965,1200*1.0035
r,off,lim=constants(h,l,.0035);t=.00298
dyn=run('retrait',24)
for x in dyn:
 delay,rev,c=[float(x[k]) for k in ('lag','rev','cap')]
 dt=min(t,delay)
 v=off+(x['initial']-off)*math.exp(-dt/(r*(12e-6+c)))
 eq=off+rev*r
 end=eq+(v-eq)*math.exp(-(t-dt)/(r*c))
 x['err_mV']=1000*(end-x['fin'])
 x['marge_mV']=1000*(.405*.98*.95-x['echant'])
 x['ok']=x['marge_mV']>=0
 assert abs(x['err_mV'])<2 and x['ok']==(end<=lim) and x['input']<.00071,x
save('retrait',dyn)
print('succès',sum(x['ok'] for x in dyn),'erreur mV',max(abs(x['err_mV']) for x in dyn))
options=[]
for name,top,bot in [('H68',49900*.9965+330*.98,4990*1.0035),('H79',h,l)]:
 r,off,lim=constants(top,bot,.0035)
 for c,rev in itertools.product((264e-9,470e-9),(0,10e-6,50e-6,100e-6)):
  eq=off+rev*r
  lag=t-r*c*math.log((5.5-eq)/(lim-eq))
  options.append(dict(cas=name,nF=c*1e9,retour_uA=round(rev*1e6),delai_max_us=round(lag*1e6,2),seuil_V=round(lim,6)))
save('limites',options)
print('délai pire',options[7],options[-1])
ramps=[]
for duration in (.1,1,5,10,12,15,20,50):
 # Tension imposée à la prise, tau du pont de mesure seul
 tau=h*l/(h+l)*25e-12
 crossing=duration*(1-lim/5.5)+tau*1000
 ramps.append(dict(descente_ms=duration,temps_SENSE_ms=round(crossing,6),marge_ms=round(2.98-crossing,6)))
save('rampes',ramps)
# Bornes pessimistes de charge et décharge. Majorer séparément R et la fuite.
bounds=[]
for label,a,b,extra in [('H68',49900,4990,330),('H79',12100,1200,0)]:
 for d in (.00325,.0035,.004):
  low=a*(1-d)+extra*.98;high=a*(1+d)+extra*1.02
  foot=b*(1+d);small=b*(1-d)
  highR=1/(1/(high+foot)+1/(34900*(1+d))+1/(44800*(1+d)))
  voltage=.405*.98*.95*(1+low/foot)-25e-9*low
  eq=highR*(100e-6+25e-9)
  wait=t-highR*470e-9*math.log((5.5-eq)/(voltage-eq))
  upper=.405*1.02*1.03*(1+high/small)+25e-9*high
  lower=.405*.98*(1+low/foot)-25e-9*low
  current=5.5*(1/(low+small)+1/(34900*(1-d))+1/(44800*(1-d)))+25e-9
  # Dissipation par borne V/Rmax courant, inclure le courant SENSE en totalité.
  p=(20/(low+small)+25e-9)**2*a*(1+d)
  bounds.append(dict(cas=label,dispersion_pct=round(d*100,4),bas_V=round(lower,7),haut_V=round(upper,7),
    fuite_ajout_nA=round(1e9*min((4.75-upper)/high,(lower-4.35)/low),3),delai_us=round(wait*1e6,2),
    trois_ponts_uA=round(current*1e6,3),reste_suspension_uA=round(2500-current*1e6,3),R_haute_mW=round(1000*p,4)))
save('bornes',bounds)
pairs=[(34800,10000),(17400,4990),(10200,2940),(11500,3320),(14300,4120),(16900,4870)]
protection=run('protection',48)
for x in protection:
 a,b=pairs[int(x['pick'])]
 e=int(x['edge']);d=e*float(x['spread'])
 for k,v,w in [('u',24900,10000),('o',a,b)]:
  for col,th in zip(('uon','uoff') if k=='u' else ('ooff','orearm'),(1.223,1.116) if e==1 else (1.183,1.076)):
   assert abs(x[col]-(th*(1+v*(1+d)/(w*(1-d)))+v*(1+d)*e*100e-9))<1e-6
 x.update(R17=a,R18=b,statique=5.25<=x['ooff']<=5.50)
save('protections',protection)
for pick,(a,b) in enumerate(pairs):
 g=[x for x in protection if int(x['pick'])==pick and float(x['spread'])==.0035]
 assert len(g)==2 and all(r['statique'] for r in g)==(pick>=2)
 print(a,b,*(round(x[c],6) for c in ('ooff','orearm') for x in g))
