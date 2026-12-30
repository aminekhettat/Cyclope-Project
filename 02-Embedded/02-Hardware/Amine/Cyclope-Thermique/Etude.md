# Cyclope GEN3 monobloc protégé — préétude du 30 décembre 2026

## Décision

Tester sur banc une plaque d’aluminium isolée côté extérieur et piloter le temps d’activité. La plaque protège surtout la carte. Même avec un dissipateur externe idéalement couplé, le port continu par temps chaud reste à démontrer. Aucun essai sur la personne avant qualification.

## Modèle LTspice

Les entrées viennent de Cyclope-Mono-aO32/F7Direct.csv pour 3,7 V à vide et 75 milliohms de commutateur. Hypothèse haute sur la chaleur produite, toute la puissance chimique devient chaleur dans le boîtier. La cellule reçoit 0,22 fois le carré du courant, d’après F4Reserve.cir, et la carte reçoit le solde. Les pertes de conversion sont déjà incluses. Pas de recharge, de variation de tension, de soleil ni de contact peau dans ce modèle.

Après équilibre à la température de l’air, 20 minutes à 511 mA soit 1,89 W, puis une minute à 1 066 mA soit 3,94 W, dix minutes hors tension et vingt minutes à 25 % de la puissance nominale, veille idéale. La minute intensive est une sollicitation hypothétique. Le dernier palier est une moyenne, valable pour des cycles rapides.

Dans thermique.cir, les tensions donnent les degrés Celsius, les courants les watts. Les capacités estimées représentent les masses et chaleurs spécifiques. Carte 7 J/K, batterie 22, coque arrière 7 et avant 6 à 10. Couplage carte vers cellule 55 K/W et cellule vers arrière 9. Deux moitiés de coque isothermes, surface totale 88,96 cm² hors clip. Échange global convection et rayonnement h de 8, 13 ou 20 W/m²/K. Résistances et coefficients à identifier sur prototype.

- Mode 0, coque seule. Carte vers avant 14 K/W et avant vers arrière 100.
- Mode 1, interface thermique et plaque. Valeurs supposées 4 et 23 K/W. La seconde correspond à 46 mm de trajet dans 10 mm² d’aluminium à 200 W/m/K.
- Mode 2, même liaison avec 60 % de surface efficace supplémentaire sur la moitié avant et 3 J/K ajoutés. C’est une cible de performance équivalant à environ 3,3 g d’aluminium supplémentaire, sans géométrie d’ailettes validée. Cette option est exclue du poids de la maquette.

## Résultats en degrés Celsius

À 25 degrés ambiants et h de 13, après 20 minutes puis au maximum du cycle complet.

- Coque seule. Avant 45,9 puis 49,5. Carte 64,6 puis 76,5. Cellule 38,3 puis 39,4.
- Plaque. Avant 45,0 puis 50,0. Carte 51,3 puis 60,2. Cellule 37,7 puis 38,8.
- Dissipateur. Avant 39,5 puis 43,4. Carte 46,0 puis 54,3. Cellule 35,0 puis 35,9.

Avec plaque, la face avant atteint 29,6 après une minute, 39,5 après cinq minutes et 30,3 en fin de cycle. À 35 degrés ambiants, ajouter 10 degrés par linéarité. Avec plaque à 35 et échange faible, le pic cellule atteint 55 degrés. Ces moyennes par zone ne prédisent ni les jonctions ni les points chauds au contact.

Pour une cible exploratoire de 40 degrés en surface, sans valeur normative, à 35 degrés et h de 13, la coque entière à 40 évacuerait au mieux 0,58 W, soit 31 % de l’activité nominale hors veille. Les gradients réduisent encore ce budget. Mesurer la veille et asservir cadence caméra et Wi-Fi à la température.

Relancer depuis ce dossier avec ~/.local/bin/ltspice -b thermique.cir puis python3 lire.py. Dans temperatures.csv, air indique la température ambiante, les suffixes numériques le temps en secondes et max le pic. Les courbes sont dans thermique.raw.

## Implantation Blender

Cyclope.blend montre l’éclaté à l’image 40 et le montage à l’image 1. Les trois PNG montrent l’ensemble extérieur, le côté branche et l’éclaté. Cotes en mm depuis la face optique. X va vers l’arrière, Y vers les lunettes, Z vers le haut. Enveloppe 96 par 26 par 16, épaisseur totale 24 avec clip. Coque de 1 mm estimée à 9,1 g par volume et densité proche de 1,05 g/cm³.

BOM.csv est la copie de Cyclope-Complement-30dec. W1, J3 et J4 retirés, TPS2553 conservé. Les 49 unités connues sont représentées par groupes fonctionnels. Passifs symboliques, réserve de 1,5 g pour auxiliaires, nappe et assemblage. Caméra avant, carte 35 par 22, ESP32-S3 côté extérieur, alimentation côté branche, USB-C dessous et commande dessus. Plaque 64 par 20 par 0,5 de 1,73 g côté extérieur, sans contact direct avec la cellule. Vérifier le dégagement radio près de la caméra, le couplage réel au blindage, les connecteurs, la fixation, les tolérances, la dilatation et le gonflement. Aucun routage ni plan de fabrication.

BAT1 reste à sélectionner. Enveloppe supposée 46 par 22 par 10 et 22 g pour la cible de 1 200 mAh du document Architecture.md. Vérifier la disponibilité de ce format. Les masses de masses.csv sont des estimations. Le barycentre est la somme des positions pondérées divisée par la masse totale.

- Masse totale 45,76 g, centre à 53,61 mm de l’avant. Clip centré à 53,6 mm. Un clip au milieu à 48 mm donnerait environ 2,5 mN·m de couple longitudinal de basculement.
- En changeant uniquement la masse de cellule de 17 à 27 g, total de 40,76 à 50,76 g et centre de 51,6 à 55,2 mm. Prévoir un réglage de quelques millimètres.
- Axe de branche supposé à Y égal à 12 mm. Décalage de 11,75 mm donnant 5,3 mN·m de torsion sous gravité. Rapprocher le boîtier de la branche et tester deux appuis antidérapants. Le centrage local ne corrige pas la charge sur une seule branche.

Peser chaque sous-ensemble puis contrôler le centre sur appui fin et le glissement sur monture factice. Sur banc instrumenté, relever carte, cellule, face externe et face côté tête à 25 et 35 degrés jusqu’au plateau, en acquisition, transmission et recharge séparément. Identifier les constantes sur la montée et le refroidissement, vérifier les limites fabricant et de contact puis tester la coupure autonome.
