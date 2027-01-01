import csv
def rows(p):
 with open(p+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
def minimum(c,g,l):
 return min(float(r['Jeu_mm']) for r in rows('passages') if (r['Cas'],r['Geste'],r['Largeur_mm'])==(c,g,str(l)))
assert minimum('RFQ','SW1',10)<0 and minimum('PA11','SW1',18)==6
assert minimum('ouvert','J3',10)<0 and minimum('ouvert','J3',6)==.4
assert min(float(r['Jeu_mm']) for r in rows('rotation'))==.3
assert len(rows('rotation'))==364
with open('masses.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('version plaque nominal_g maximum_g incertitude_g marge_g'.split())
 for r in rows('../74-masse/bilan'):
  # Deux lames 840 mm³, prise 6 x 6 x 1,3. Hypothèses majorées de fabrication.
  v=840+6*6*1.3
  nom=float(r['nom_g'])-1.22092+v*.001+.15
  maxi=float(r['max_modele_g'])-1.66928+v*1.12*.00110+.35
  w.writerow([r['version'],r['plaque'],round(nom,4),round(maxi,4),.10,round(49.90-maxi,4)])
print(len(rows('passages')),len(rows('masses')),sum(float(r['marge_g'])>=0 for r in rows('masses')))
assert minimum('guide','Guide',6)==.4 and minimum('guide','Doigt',14)==.7
assert minimum('guide','Levier J2',5)==.15
assert len(rows('masses'))==35
