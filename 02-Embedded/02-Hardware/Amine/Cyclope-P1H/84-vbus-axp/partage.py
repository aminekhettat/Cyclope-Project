"""Étude de sensibilité, après autorisation de courant, hors défaut."""
import csv
with open('../78-autonomie/mesures.csv') as f:
 p=sorted({float(r['mW']) for r in csv.DictReader(f,delimiter=';') if r['banc']=='portH78'})
assert len(p)==4
with open('plafonds.csv') as f:
 limits=list(csv.DictReader(f,delimiter=';'))
with open('partage.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Chemin Vsyst_V Charge_mA mW I_SYS_mA Marge_moy_mA Marge_acq_mA Marge_tx_mA Marge_pointe_mA'.split())
 for h in limits:
  # Source already authorised. Index odd = extra TPS2553 stage.
  cap=min(350.,float(h['avant_DPM_haut_mA']),343.318874 if float(h['ajout_ohm']) else 1e6)
  for vs in (3.2,4.2):
   for charge in (50,125,200,300):
    for power in p:
     margins=[round(cap-charge-q/vs,3) for q in (power,740,1184,3300*.858/.84)]
     w.writerow([h['cas'],vs,charge,power,round(power/vs,3),*margins])
with open('partage.csv') as f:
 rows=list(csv.DictReader(f,delimiter=';'))
assert len(rows)==256
case=[x for x in rows if x['Chemin']=='3' and x['Vsyst_V']=='4.2' and x['Charge_mA']=='125']
assert len(case)==4 and min(float(x['Marge_moy_mA']) for x in case)>31
assert all(float(x['Marge_tx_mA'])<0 for x in case)
