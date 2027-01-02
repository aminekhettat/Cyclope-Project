"""Courant unitaire à chaud, chaîne série AL1 et borne surfacique par Cauchy-Schwarz."""
import csv,math
from pathlib import Path
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def save(p,h,t):
 with open(p+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(t)
zones=[r for r in read('Espace.csv') if r['Extension_mm']=='100' and r['Jeu_mm']=='0.15']
assert [r['Vias_accessibles'] for r in zones]==['0 1','2 4']
layers=read('Ilots.csv')
assert sorted((i['Couche'],i['Vias']) for i in layers if ' ' in i['Vias'])==[('0','0 5'),('2','0 1'),('2','2 4'),('3','1 4'),('3','3 5')]
assert all(any(p in r['Pads'].split() and r['Vias']==v for r in layers) for p,v in [('U1.18','2'),('U151.1','3')])
out=[];lim=[];parts=[]
for fab,inner in [('J',14),('P',30)]:
 for step in ['0.04','0.02']:
  base='../232-courant/'+fab+'-AL1-'+step+'-'
  vals=[float(r['P_mW_par_A2'])*1.1965 for r in read(base+'Feuilles.csv')]
  tubes=read(base+'Tubes.csv')
  for t in tubes:assert min(abs(abs(float(t['I_par_A']))-i) for i in (0,1))<1e-6
  vals.append(sum(float(t['R_mOhm'])*float(t['I_par_A'])**2 for t in tubes)*1.1965)
  total=float(read(base+'Z.csv')[0]['io'])*1.1965
  assert abs(total-sum(vals))<1e-5
  fixed=total-vals[2]
  rho=17.24*1.1965/(.8*inner)
  # Les contacts sont volontairement élargis jusqu'au rayon extérieur du via de 0,40 mm.
  lb=0
  for r in zones:
   d=float(r['Distance_mm'])-.4;area=float(r['Maximum_mm2'])
   lb+=rho*d*d/area
   if step=='0.02':parts.append([fab,r['Via1'],r['Via2'],d,area,rho,rho*d*d/area])
  sol=read('Maximum-'+step+'.csv')[0]
  assert abs(fixed-(float(sol['Total_mOhm'])-float(sol['In2_mOhm']))*1.1965)<.2
  new=1.1965*float(sol['In2_mOhm'])*14/inner
  assert lb<=new<=vals[2]
  out.append([fab,step,*vals,total,fixed,lb,fixed+lb,new,fixed+new])
  if step=='0.02':
   for ref in read('../236-marge-io/Seuils.csv'):
    if ref['Fab']!=fab:continue
    budget=float(ref['Serie_bas_mOhm'])
    high=float(ref['Serie_haut_mOhm'])
    lim.append([fab,ref['Branche_mOhm'],budget,high,budget-175,high-175-fixed-lb,budget-fixed-new,budget-total])
for step in ("0.04","0.02"):
 j,p=[r for r in out if r[1]==step]
 assert j[0]=="J" and p[0]=="P" and abs(j[4]*14/30-p[4])<1e-5
 assert abs(j[8]-p[8])<1e-5
assert max(abs(out[i][-1]-out[i+1][-1]) for i in (0,2))<.14
save('Contributions','Fab Pas_mm Recto In1 In2 Verso Vias Total Fixe Borne_In2 Borne_totale In2_etendu Total_etendu',out)
save('Bornes','Fab Via1 Via2 Distance_utile_mm Aire_max_mm2 R_carre_mOhm R_min_mOhm',parts)
save('Budget','Fab Nappe_mOhm Serie_basse Serie_haute AL1_cible Marge_optimiste_175 U151_max_etendu U151_max_actuel',lim)
