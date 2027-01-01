"""Contrôle du courant simultané de retour et du trajet série VBUS."""
from pathlib import Path
import csv,math
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
out=[]
for fab in ('J','P'):
 tubes=read(fab+'-GND-0.14-Tubes')
 # Sélection par coordonnées car les indices ne sont pas un identifiant physique.
 def chemin(x,y,j):
  return {r['Port']:float(r['I_par_A']) for r in tubes if abs(float(r['X_mm'])-x)<1e-5 and abs(float(r['Y_mm'])-y)<1e-5 and int(r['Etage'])==j}
 c=chemin(112.25,68.45,0);d=chemin(119.32,75.22,2);g=chemin(110.68,75.22,2)
 assert all(abs(c['J1.'+s]-1)<1e-8 for s in ['A1','B12','A12','B1'])
 for v,n in [(d,'J1.A1'),(g,'J1.A12')]:
  assert abs(v[n]-1)<1e-8
 details=read('../232-courant/Detail-'+fab)
 base={}
 for r in details:
  if r['Coin']=='Chaud' and r['Net']=='GND':
   base.setdefault((r['Profil'],r['USB_A'],r['Phase']),{})[r['Port']]=float(r['A'])
 for r in read('Phases'):
  if r['Fab']!=fab:continue
  i=base[r['Profil'],r['Port_A'],r['Phase']].copy()
  ref=i.pop('prise')
  i.update({'J1.A1':float(r['A1_B12_A']),'J1.A12':float(r['A12_B1_A'])})
  assert abs(sum(i[n] for n in ('J1.A1','J1.A12'))-ref)<1e-7
  def amp(z):return sum(i[k]*z[k] for k in i)
  assert abs(amp(d)+amp(g)-ref)<1e-7
  out.append([fab,r['Profil'],r['Port_A'],r['Pos'],r['Neg'],r['Phase'],r['ms'],ref,amp(c),amp(d),amp(g)])
 for label in ('Charge_active','Charge_seule'):
  sel=[r for r in out if r[0]==fab and r[1]==label and r[2]=='1.0' and r[3]==r[4]=='egaux']
  print(fab,label,[math.sqrt(sum(float(r[6])*r[j]**2 for r in sel)/200) for j in range(7,11)])
  for row in sel:print(row[5],row[7],row[8])
with open('Commun.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Fab Profil Port_A Pos Neg Phase ms I_USB_A I_via_U1_A I_S1_droite_A I_S1_gauche_A'.split());w.writerows(out)
assert len(out)==500
