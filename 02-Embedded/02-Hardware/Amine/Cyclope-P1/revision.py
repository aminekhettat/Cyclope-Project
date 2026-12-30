import csv
def read(n):return list(csv.reader(open('../Cyclope-Complement-30dec/'+n+'.csv'),delimiter=';'))
def save(n,r):
 with open(n+'.csv','w') as f:csv.writer(f,delimiter=';').writerows(r)
h,*r=read('Risques')
r=[x for x in r if x[0] not in ('T1','T4','T7')]
r+= [line.split(';') for line in """M1;Brûlure sans alerte au contact;Dissipation prolongée par temps chaud;Ancien modèle à 35 °C défavorable et aucune coupure qualifiée;10;6;9;2;3;Limiter puissance et couper indépendamment sur sonde coque puis injecter panne CPU;Thermique;faible
M2;Cellule percée avec risque de feu sans alerte;Compression accidentelle par pince ou gonflement;Volume indicatif sans butées qualifiées;10;3;10;2;3;Isoler pack des efforts par nervures et contrôler jeux sur gabarit gonflé;Mécanique;faible
M3;Perte de flux;Désaccord antenne proche tête et métal;Implantation seule exposition répétée;8;6;8;3;3;Éloigner métal et tester débit en rotation sur fantôme;Radio;faible
M4;Perte image par nappe rompue;Pli permanent non qualifié;Rayon modélisé sans essai;8;5;9;2;3;Brider sans traction et tester continuité après vibrations;Intégration;faible
M5;Chute et perte de visée;Glissement sous efforts répétés;Calcul statique seul;8;5;8;2;3;Pince réglable antidérapante et cycles sur montures;Mécanique;faible
M6;Échauffement USB sans avertissement;Contamination occasionnelle du port de charge;Aucune détection locale validée;10;4;9;2;3;Capot et inhibition matérielle sur surchauffe avec test humidité;Charge;faible
M7;Blocage I2C et perte télémétrie;Parasites ponctuels de commutation;Retour local prévu sans mesure;7;4;8;2;3;Plan continu et vérification des fronts sous rafales;Carte;faible
M8;Image dégradée;Capteur chauffé au-delà de la zone stable en usage soutenu;Température capteur absente du modèle;6;5;10;2;3;Écarter diffuseur et mesurer bruit et température sur mire;Optique;faible
M9;Perte du 3 V3 au démarrage;EN dépendant du calculateur éteint si logique mal définie;Rappel bas sans séquence autonome prouvée;8;5;8;2;3;Commander depuis domaine permanent et tester démarrage à froid;Alimentation;faible""".splitlines()]
for x in r:
 s,o,d,a,c=map(int,x[4:9]);x.extend([s*o*d,s*o,s*a*c,'Sécurité' if s>=9 else 'Action' if s*o*d>=100 else 'Suivi'])
save('AMDEC',[h+['NPR','Criticité','NPR cible','Priorité']]+sorted(r,key=lambda x:-x[-4]))
h,*r=read('BOM')
for x in r:
 n=x[1];x[0]='P1';x.append({'W1':'Retirer','J3,J4':'Retirer','D1':'Réexaminer ESD','D2':'Réexaminer ESD','Q1,Q2':'Comparer TCA9406','U6':'Comparer TLV75528PDBVR','R9':'Passer à 0,1 %','R10':'Passer à 0,1 %','R7,R8':'Recalculer','R12,R13':'Recalculer','J2':'Vérifier contacts et orientation','AUX3':'Inclure adaptation et isolation','BAT1':'Sélection à faire'}.get(n,'Conserver pour étude'))
save('BOM-P1',[h+['Décision P1']]+r)
pins='NC AGND SIO-D AVDD_2V8 SIO-C RESET VSYNC PWDN HREF DVDD_1V5 DOVDD_2V8 D7 MCLK D6 DGND D5 PCLK D4 D0 D3 D1 D2 NC NC'.split()
save('CAM1',[['Contact module','Signal plan p.3']]+list(enumerate(pins,1)))
