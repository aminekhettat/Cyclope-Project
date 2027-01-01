from controle import *
runs=run('retrait',24)
seen=set()
for x in runs:
 p=int(x['pick']);cap=float(x['cap']);rev=float(x['rev'])
 seen.add((p,cap,rev))
 a,b=24900*.9965,10000*1.0035
 h,l=(12100*.9965,1200*1.0035) if p==2 else (49900*.9965+323.4,4990*1.0035)
 ov=(13140 if p else 44800)*1.0035
 r=1/(1/(a+b)+1/(h+l)+1/ov+1e-9)
 extra=1e-7*b/(a+b)+25e-9*l/(h+l)+5.5e-9
 eq=r*(rev+extra)
 lim=.45*(1+a/b)-a*1e-7
 def voltage(ms):return eq+(x['v0']-eq)*math.exp(-(ms*.001-5e-9)/(cap*r))
 err=max(abs(x['u'+str(t)]-(voltage(t)+a*1e-7)*b/(a+b)) for t in (3,10,20,50))
 assert err<.001 and abs(x['s3']-(voltage(3)+h*25e-9)*l/(h+l))<.001,(x,err)
 x.update(Vinf=round(eq,6),Vport_max_SD=round(lim,5),erreur_mV=round(err*1000,4),
          SD_ms=round(1000*r*cap*math.log((x['v0']-eq)/(lim-eq)),4) if eq<lim else 'jamais',
          max_uA=round(1e6*(lim/r-extra),3),presence_basse=int(x['s3']<.405*.98*.95),
          SD_10ms=int(x['u10']<.45))
assert seen==set(itertools.product(range(3),(264e-9,470e-9),(0,10e-6,100e-6,200e-6)))
save('retrait',runs)
for x in runs:
 if float(x['cap'])==470e-9:print(x['pick'],x['rev'],x['SD_ms'],x['max_uA'],x['presence_basse'],x['SD_10ms'])
# Borne complémentaire sur la décharge, toutes résistances au maximum
# pour Req, seuil traité séparément au minimum. Charge inverse permanente.
limits=[]
for p in range(3):
 r=1/(1/(34900*1.0035)+1/((13140 if p else 44800)*1.0035)+1/((13300 if p==2 else 54890)*1.0035+(0 if p==2 else 336.6)))
 for rev in (0,10,50,100,150,200):
  eq=r*(rev+.125)*1e-6
  val=470e-9*r*math.log((5.5-eq)/(lim-eq)) if eq<lim else math.inf
  limits.append(dict(pont=p,injection_uA=rev,limite_V=round(lim,6),asymptote_V=round(eq,6),
                     decharge_max_ms=round(val*1e3,4) if math.isfinite(val) else 'non bornée',
                     retour_max_10ms_uA=round((lim-5.5*math.exp(-.01/(470e-9*r)))/(1-math.exp(-.01/(470e-9*r)))/r*1e6-.125,2)))
save('limites',limits)
assert all(x['SD_10ms'] for x in runs if x['pick']=='2')
assert any(x['presence_basse'] and not x['SD_10ms'] for x in runs)
