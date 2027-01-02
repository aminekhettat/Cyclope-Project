"""Confrontation des codes 62h, du courant au connecteur et du cuivre H227."""
from pathlib import Path
import math,sys,hashlib,os
root=Path.cwd()
pdf=Path.home()/'.cache/cyclope-validation/h84axp/axp.pdf'
if pdf.exists():assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='9e51d16d84d905c32a001a123be8e6c58213ee21e42d5bdb1458b731dba10f6d'
os.chdir('../232-courant')
sys.path.insert(0,str(Path.cwd()))
import charges as h
data=h.read('Synthese')
aux=.0015
# Pas de crédit aux codes 1 à 3 absents de l'énumération documentaire.
codes={4:100,5:125,6:150,7:175,8:200,9:300}
assert all(ma==(25*k if k<=8 else 200+100*(k-8)) for k,ma in codes.items())
assert 320 not in [200+100*(k-8) for k in range(9,17)]
# Contrôle séparé de la convention câble et U2 à partir des 64 plateaux H84.
paths=h.read('../84-vbus-axp/chemins')
ref=h.read('../84-vbus-axp/marges')
assert len(ref)==64
for r in ref:
 w=paths[int(r['cas'])]
 v=float(w['Source_V'])-float(w['Câble_ohm'])*float(r['prise_mA'])/1e3-(.045+float(w['Ajout_ohm']))*float(r['demande_mA'])/1e3
 assert abs(v-float(r['AXP_V']))<3e-6
rows=[];details=[];bound=[];inhibit=[]
for fab in ('J','P'):
 limits={(r['Net'],r['Port']):float(r['I10_A']) for r in data if r['Fab']==fab and (r['Net'] in ('USB5','VBUS') or (r['Net'],r['Port'])==('GND','prise'))}
 assert len(limits)==3 and min(limits.values())==.264
 for mode in ('Charge_seule','Charge_active'):
  def evaluate(command,cap):
   seq=[]
   for j,phase in enumerate(h.profiles[mode]):
    c,drop,m,fail=h.solve(fab,70,3.7,.14,mode,(*phase[:-1],command),cap)
    i=c['USB5']['prise']
    assert abs(i-c['VBUS']['entree'])<1e-8 and abs(i-c['GND']['prise'])<1e-8
    dv=sum(drop[k] for k in limits)/1000
    assert abs(5-i*.24-dv-4.36-m['USB'])<1e-7
    # Auxiliaires pris avant U2. Imputer aussi leur courant aux trois sections par excès.
    dv+=aux*sum(1.1965*h.matrix(fab,n)[p][p] for n,p in limits)
    seq.append((phase[0],i+aux,-c['BAT']['pack'],dv,fail or 'OK'))
   assert sum(p[0] for p in seq)==200
   return seq
  # La suspension de charge n'éteint pas le chemin de puissance.
  if mode=='Charge_active':
   for cap in (.35,.5,1.):
    seq=evaluate(0.,cap)
    avg,rms,peak=h.moment([(d,i) for d,i,*_ in seq])
    umin=min(4.75-i*.55-(i-aux)*.045-dv for d,i,b,dv,f in seq)
    inhibit.append([fab,cap,rms,peak,.5-peak,umin-4.36*1.03,-min(r[2] for r in seq)])
  for k,ma in codes.items():
   for cap in (.35,.5,1.):
    for factor in (.8,1.,1.2):
     ic=ma*factor/1000
     seq=evaluate(ic,cap)
     avg,rms,peak=h.moment([(d,i) for d,i,*_ in seq])
     net=sum(d*b for d,i,b,*_ in seq)/200
     assert net<=ic+1e-8 and peak<=cap+aux+1e-8
     durations=sum(d for d,i,b,*_ in seq if b<ic-1e-7)
     worst=10
     for j,(d,i,b,dv,f) in enumerate(seq):
      for src in (4.75,5.25):
       for cable in (.15,.55):
        u=src-i*cable-(i-aux)*.045-dv
        worst=min(worst,u)
        details.append([fab,mode,k,ma,cap,factor,j,d,src,cable,i,b,dv,u,u-4.36*1.03,u-4.371,f])
     rows.append([fab,mode,k,ma,cap,factor,avg,rms,peak,net,durations,.264-rms,.1-peak,.5-peak,1-peak,worst,worst-4.36*1.03,ic-.125])
  for cap in (.35,.5,1.):
   for right in (.1,.5,1.):
    def passes(v):
     seq=evaluate(v,cap)
     _,rms,peak=h.moment([(d,i) for d,i,*_ in seq])
     return rms<=.264 and peak<=right
    lo=0;hi=.32
    if not passes(1e-8):
     bound.append([fab,mode,cap,right,'','Aucun']);continue
    assert not passes(hi)
    for _ in range(26):
     mid=(lo+hi)/2
     if passes(mid):lo=mid
     else:hi=mid
    allowed=[ma for ma in codes.values() if 1.2*ma<=lo*1000]
    bound.append([fab,mode,cap,right,lo,max(allowed) if allowed else 'Aucun'])
os.chdir(root)
h.write('Suspension','Fab Plafond_AXP_A Eff_A Pic_A Marge500_A Garde_DPM_V Appoint_pic_A',inhibit)
h.write('Courants','Fab Mode Code62 Consigne_mA Plafond_AXP_A Facteur Moy_A Eff_A Pic_A Net_cellule_A Limitation_ms Marge_cuivre_A Marge100_A Marge500_A Marge1000_A AXP_min_V Garde_DPM_V Ecart_fin125_A',rows)
h.write('Tensions','Fab Mode Code62 Consigne_mA Plafond_AXP_A Facteur Phase ms Source_V Cable_ohm Prise_A Charge_A Chute_cuivre_V U1_V Garde_DPM_V Garde_4371_V Echecs_H232',details)
h.write('Seuils','Fab Mode Plafond_AXP_A Droit_USB_A Consigne_limite_A Plus_grand_palier_120pct_mA',bound)
assert (len(rows),len(details),len(bound))==(216,2160,36)
# Contrôle des paliers par rapport à la minuterie sans créditer de ralentissement.
# Durée Q/I de référence, sans phase CV ni précharge. Aucun modèle chimique.
timer=[]
for ma in codes.values():
 for capacity in (1200,1600):
  for factor in (.8,1.,1.2):
   cc=ma*factor
   hours=capacity/cc
   timer.append([ma,capacity,factor,cc,hours,12-hours,cc-125,125/cc])
h.write('Minuterie','Consigne_mA Capacite_mAh Facteur CC_mA Equivalent_CC_h Reserve_12h_h Ecart_ITERM_mA Ratio_fin_CC',timer)
# Le plafond d'entrée peut prendre plusieurs valeurs pour le même réglage.
# Vérifier simultanément les deux extrémités, indépendamment de la précision de la charge.
screen=[]
for fab in ('J','P'):
 for mode in ('Charge_seule','Charge_active'):
  for k,ma in codes.items():
   subset=[r for r in rows if r[:3]==[fab,mode,k] and r[4] in (.35,.5)]
   assert len(subset)==6
   rms=max(r[7] for r in subset)
   peak=max(r[8] for r in subset)
   dpm=min(r[16] for r in subset)
   cc=min(r[17] for r in subset)
   reasons=[]
   if rms>.264:reasons.append('Cuivre')
   if peak>.5:reasons.append('Port')
   if dpm<0:reasons.append('DPM')
   if cc<=0:reasons.append('ITERM')
   if 1600/(ma*.8)>=12:reasons.append('Temps')
   screen.append([fab,mode,k,ma,rms,peak,dpm,cc,12-1600/(ma*.8),','.join(reasons) or 'Essai'])
assert [(s[0],s[1],s[3]) for s in screen if s[-1]=='Essai']==[(f,'Charge_seule',m) for f in ('J','P') for m in (175,200)]
h.write('Selection','Fab Mode Code62 Consigne_mA Eff_max_A Pic_max_A Garde_DPM_min_V Ecart_fin_min_A Reserve_CC_min_h Motif',screen)
