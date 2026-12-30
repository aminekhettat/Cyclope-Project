import csv
source={r['code']:r for r in csv.DictReader(open('rapports/stock.csv'),delimiter=';')}
texte="""B U1 3036461 Gestion 1S et jauge. Configuration OTP et disponibilité à confirmer
B SW1 221681 Contact PWRON. Vérifier effort et joint
B J1 165948 Entrée USB-C 5 V uniquement. Étanchéité à qualifier
B R1,R2 23186 Rd CC1 et CC2 indépendants 5,1 kΩ. Ajouter détection du courant annoncé
B C1 15849 BAT 1 µF
B C2,C3 45783 VSYS 2 fois 22 µF près de U1
B C4 15850 VBUS 10 µF à valider avec limite USB
B U2 55266 Sortie dédiée protégée 1,5 A continu. EN doit rester bas au repos
B R3 22809 ILIM 15 kΩ 1 pour cent. Vérifier courant sûr de la cellule
B R4 25804 FAULT sortie ouverte 10 kΩ vers logique compatible
B R5 25803 100 kΩ rappel EN au zéro à vérifier
B R6 23162 IRQ 4,7 kΩ si câblé
B Q1,Q2 52895 Adaptation SDA SCL à qualifier à 1,8 V
B R7,R8 4190 Tirages 2,2 kΩ vers 1,8 V
B D1 85402 Candidat ESD départ. Ne garantit pas la protection VIN
C D2 85402 Candidat ESD arrivée. À revoir pour VIN absolu 6 V
C C5,C6 15850 Entrée convertisseur 2 fois 10 µF. Cible effective 10 µF
C C7,C8 14663 Découplages rapides entrée et sortie 100 nF
C U3 2845237 Buck-boost 3,309 V
C L1 668312 470 nH 26 mΩ. Contrôler saturation et thermique
C R9 23194 Retour haut 511 kΩ
C R10 23265 Retour bas 91 kΩ
C R11 25803 PG 100 kΩ
C C9,C10,C11 45783 Sortie 3 fois 22 µF. Cible effective totale 33 µF
C U4 2913202 Module ESP32-S3. Vérifier antenne et broches PSRAM
C R12,R13 4190 Tirages 2,2 kΩ vers 3,3 V
C R14 25804 EN ESP 10 kΩ. Temporisation à revoir avec PG
C C12 15849 EN ESP 1 µF
C U5 2867152 Cœur caméra 1,5 V
C U6 2891263 Analogique et IO 2,8 V. Valider ordre des rails
C C13,C14,C15,C16 15849 Entrées et sorties des deux LDO 1 µF à confirmer sous polarisation
C C17,C18,C19 14663 Proximité FPC 100 nF par domaine
C J2 49166984 24 contacts pas 0,5 mm. Sens et brochage à confirmer
B BAT1 - Cellule protégée 1S et sonde TS compatibles à sélectionner
BC W1 - Cuivre souple 30 cm paire puissance AWG24 plus SDA SCL et retours dédiés si nécessaire
BC J3,J4 - Connectique détrompée étanche hors USB et tenue mécanique à définir
C CAM1 - IADIY DCM3M120M7. Vérifier version sans filtre IR
B AUX1 - Passifs PMIC VREF VRTC ALDO et DCDC selon variante OTP à compléter
B AUX2 - Détection CC protection entrée et commande EN selon stratégie retenue
C AUX3 - Adaptation niveaux XCLK SCCB DVP RESET et PWDN après confirmation du module"""
with open('rapports/BOM.csv','w') as f:
 w=csv.writer(f,delimiter=';')
 w.writerow(['boitier','designateurs','quantite','code','reference','stock_affiche','canPresaleNumber','notes','lien'])
 for line in texte.splitlines():
  b,d,c,n=line.split(' ',3)
  a=source['C'+c] if c!='-' else {}
  w.writerow([b,d,'?' if d.startswith('AUX') else d.count(',')+1,a.get('code'),a.get('mpn'),a.get('overseasStockCount'),a.get('canPresaleNumber'),n,a.get('page')])
