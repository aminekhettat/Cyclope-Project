"""Contrainte si C18 seul fournissait l'incrément de courant pendant la rampe."""
import csv,itertools
def lire(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def r(f):
 t,=lire(f);assert abs(float(t['Direct_mOhm'])-float(t['Superposition_mOhm']))<1e-5
 return float(t['Superposition_mOhm'])
def ecrire(p,header,rows):
 with open(p,'w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(header.split());w.writerows(rows)
cas=lire('../198-coeur/ModuleDC.csv')
assert len(cas)==432
masse=r('H198-GND-0.14.csv')
rows=[];bilan=[]
for rev in (179,198):
 d=r(f'H{rev}-DVDD-0.02.csv')
 assert abs(d-r(f'H{rev}-DVDD-0.04.csv'))<.05
 for fpc in (26,40,80):
  budget=min(float(t[f'DV{rev}_mV']) for t in cas if int(t['Boucle_mOhm'])==fpc)-1430
  cuivre=(masse+d)*1.1965
  rfpc=fpc*1.17685
  bilan.append([rev,fpc,d,masse,d+masse,cuivre,rfpc,budget])
  for c,tr,esr in itertools.product((50,100),(5,20,100),(10,50)):
   # mV, ns, mA et nF. Toute la composante supplémentaire passe par C18.
   di=20
   resistif=di*(cuivre+rfpc+esr)/1000
   capacitif=di*tr/(2*c)
   restant=budget-resistif-capacitif
   lmax=restant*tr/di if restant>0 else None
   rows.append([rev,fpc,c,tr,esr,budget,resistif,capacitif,restant,lmax,*[restant-L*di/tr for L in (1,5,10)]])
ecrire('Boucles.csv','Revision FPC25_mOhm DV20_mOhm GND20_mOhm Carte20_mOhm Carte70_mOhm FPC70_mOhm Garde_initiale_mV',bilan)
ecrire('Rampe.csv','Revision FPC25_mOhm C_nF Rampe_ns ESR_mOhm Garde_initiale_mV Chute_R_mV Chute_C_mV Solde_mV L_max_nH Solde1nH_mV Solde5nH_mV Solde10nH_mV',rows)
for t in bilan:
 if t[1]==40:print(t)
for t in rows:
 if t[1:5]==[40,50,5,50]:print(t)
