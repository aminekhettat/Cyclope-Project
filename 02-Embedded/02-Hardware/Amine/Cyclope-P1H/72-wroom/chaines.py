"""Chaînes de cotes H20 et H35. Valeurs en mm, montage référencé aux plages."""
import csv
def rows(p):
 with open(p+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(p,h,vals):
 with open(p+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(vals)
pack=[]
for dy in (0,.4,1):
 for pct in (0,5,10,15):
  y=11*(1+pct/100)
  pack.append([dy,pct,round(y,3),round((14+dy-y-.8-1)/2,4)])
save('pack','Delta_Y Dilatation_pct Poche Marge_par_face',pack)
data=[]
for bot,top in [(0,0),(.35,.05),(.55,.25),(.55,.45)]:
 for profil,inf,sup in [('Nominal',0,0),('Cible',.3,.35),('Atelier',.4,.5)]:
  data.append([round(29+bot+top,2),bot,top,profil,round(.05+bot-inf,3),round(.45+top-sup,3),round(.25+top-sup,3)])
save('hauteur','Z Bas_ajout Haut_ajout Profil Jeu_FR4 Jeu_STEP Jeu_RFQ_sensibilité',data)
assert rows('Cyclope-P1')==rows('Integration')
assert len(rows('surfaces'))==26
assert all(float(r['Conflit_appuis'])==0 for r in rows('surfaces')[1:])
for p in ['kicad','drc_usb']:
 for r in rows(p):
  assert int(r['Géométrie'])==(4 if r['Cas'].endswith('J0.55') else 0)
  assert int(r['Parité'])==0 and int(r['Non_connectés'])==235
for p in ['surfaces','usb']:
 for lim in [0,.10]:
  r=next(r for r in rows(p) if (p=='surfaces' or r['Cas'].endswith('bloc')) and float(r['Ratio_net'])>=lim)
  print(p,lim,r['Cas'],r['Solde_net'])
