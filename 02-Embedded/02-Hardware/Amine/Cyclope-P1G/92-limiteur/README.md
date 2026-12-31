# 92 · Une LED peut-elle protéger l’entrée EN du fusible ?

**Décision — écarter cette solution pour le produit.** La LED en conduction directe limite efficacement la tension dans le modèle. Son comportement à faible courant reste inconnu et une inversion au montage supprime la protection. Le nouveau pont rend aussi la commande trop sensible à l’humidité. Le [lot 90](../90-fronts/README.md) reste le support de comparaison pour le verrou. Aucun des trois lots n'est libéré en fabrication.

[Schéma F01](Principal.pdf) · [Carte principale](KiCad/Marge/Principal.kicad_pro) · [Verrou 90](KiCad/Protege.kicad_pro) · [Modèle assemblé](Cyclope-Limiteur.blend) · [Bilan des essais](bilan.txt)

## Raisonnement

Le filtre du [lot 91](../91-uvlo/README.md) retarde la montée de UV, mais laisse passer une surtension durable. Ici R4 reste à 390 kΩ, R16 passe de 150 à 165 kΩ et la LED bleue D6 remplace C43. Son anode rejoint UV, sa cathode la masse. Le courant détourné par D6 réduit la tension sur U2.1 quand l'entrée monte. D6 n'a aucune fonction d'affichage utilisateur. U5 conserve la protection côté connecteur. La commande utilisateur de marche et arrêt reste distincte.

La [fiche XINGLIGHT XL-0201UBC](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7696/XL-0201UBC.pdf) indique 2,6 à 3,2 V à 20 mA et une tension inverse maximale de 5 V. Le courant disponible pour D6 est bien plus faible. Les simulations emploient une loi exponentielle ajustée à ces deux extrêmes à 27 °C, un facteur d'idéalité supposé de 3 et 10 Ω en série. Les essais balayent aussi 2 à 50 pF de capacité à polarisation nulle. Ces hypothèses ne bornent ni la dispersion ni les variations thermiques. La [fiche TI TPS25947, §6 et §8](https://www.ti.com/lit/ds/symlink/tps25947.pdf) donne 5 V en fonctionnement sur EN et 6,5 V en limite absolue. La tension de montée est comprise entre 1,183 et 1,223 V.

## Deux effets à mesurer séparément

![Plage de franchissement des seuils selon la résistance parasite](fenetre.svg)

Le graphique représente la tension de la source au franchissement de EN. Le pont du lot 92 favorise le démarrage à 4,75 V au prix d’une activation potentiellement prématurée. Sur la rampe lente, avec 1 MΩ de fuite, la commande peut être active dès 3,147 V et persister à la descente jusqu'à 2,834 V dans les cas étudiés. Les temporisations internes du fusible, son verrouillage et le chargeur ne sont pas modélisés. On ne peut pas déduire le courant transmis ou un démarrage de la caméra de ce seul franchissement.

À l'autre extrémité, pour atteindre 1,223 V avec une source à 4,75 V, le courant disponible dans le pire coin résistif vaut

    (4,75 − 1,223) / 393,9 kΩ − 1,223 / 163,35 kΩ − 1,223 / 1 MΩ − 0,1 µA = 0,144 µA

C'est la marge restante pour D6 et les autres fuites. Le dernier terme couvre le courant d'entrée de U2. Une sonde de 10 MΩ consomme à elle seule 0,122 µA à ce point. Utiliser une mesure à très haute impédance et caractériser sa capacité.

## 2 304 exécutions LTspice 26.2.1

|Circuit et données|Résultat|Limite|
|---|---|---|
|[Paliers](palier92.cir) · [1 152](palier.csv)|4,75 V et fuite 1 MΩ, minimum de 1,237 V sans perte additionnelle et de 1,187 V avec une conductance absorbant 0,5 µA à 1,223 V.|La charge peut rester inhibée. Courant maximal simulé dans D6 de 251,3 µA sur l’ensemble des paliers.|
|[Plateaux](ecretage92.cir) · [384](ecretage.csv)|D6 directe, maximum de 2,540 V et 0 dépassement sur 96. Ouverte, pic de 8,671 V et 96 dépassements. En court-circuit de 1 Ω, EN reste bas.|En inversion, le modèle sans avalanche atteint également 8,671 V. Au-delà des 5 V inverses, le composant réel est hors spécification.|
|[Insertion](insertion92.cir) · [576](insertion.csv)|À 20 V, maximum de 2,534 V sur UV. Sur les 192 cas à cette tension, 12 dépassent 10 V/µs à la descente en entrée. La pointe vaut 16,29 V/µs.|U2 ouvert. La commande OV atteint encore 5,552 V, au-delà de sa plage recommandée de 0,5 à 1,5 V.|
|[Rampes](fenetre92.cir) · [192](fenetre.csv)|Pour une montée de 0 à 7 V en 2 ms, à 1 GΩ sans fuite ajoutée, EN peut permettre la conduction avant détection OV pendant 601 µs sur le lot 92.|La mesure accord additionne le temps où les comparaisons extrêmes sont compatibles. Le paramètre photo représente un puits additionnel hypothétique pour les trois lots.|

Les plateaux au-delà de 28 V constituent des défauts numériques hors limite de l'entrée U2. Aucun essai de conformité ESD ne se déduit de ces résultats. Conserver les essais [IEC 61000-4-2](../02-esd/README.md) sur produit complet, avant et après vieillissement.

## KiCad, Blender et approvisionnement

Le [contrôle de parité](controle.txt) retrouve les connexions de la version 91 hors remplacement de C43. Les [pastilles spécifiques](KiCad/Marge/Cyclope.pretty/XL-0201UBC.kicad_mod) suivent la page 7 du dessin XINGLIGHT, largeur (0,58 − 0,24)/2 = 0,17 mm, hauteur 0,28 mm. Sur B.Cu, la broche 1 est à Y = 65,945 mm et la 2 à Y = 66,355 mm. Le retour rejoint le via GND par une piste dédiée. Les deux projets passent ERC, DRC et parité. La [distance UV à USB5](proximite.csv) reste à 0,1268 mm hors zones. Le modèle Blender vérifie une enveloppe de 0,65 × 0,35 × 0,50 mm pour D6, sans collision nominale. L’orientation de la puce, la pose, le pochoir et les tolérances restent à confirmer.

Les [trois composants suivis](catalogue.csv) étaient disponibles lors du relevé. [C3646921](https://jlcpcb.com/partdetail/XINGLIGHT-XL0201UBC/C3646921) coûte de 0,0325 à 0,0667 USD hors assemblage. [C38706](https://jlcpcb.com/partdetail/C38706) remplace C25755. [C25782](https://jlcpcb.com/partdetail/C25782) est conservé. La [nomenclature globale](ensemble.csv) contient 209 positions pour 68 références d’achat distinctes.

## Reproduire et décider

Sur copie du dossier de travail avec les lots précédents, exécuter python3 variante.py, lancer les quatre .cir avec LTspice puis conserver les .log homonymes. Exécuter bash verifier.sh sous KiCad 9 avec pcbnew, Shapely et Blender 5. Les colonnes premier, dernier et fin du banc de rampes sont des durées cumulées, converties en tensions par figure.py pour la montée monotone lente.

Sur un coupon passif sans U2 ni batterie, relever le courant de D6 à 1,223 V avec résolution suffisante pour vérifier la marge de 144 nA, en température et sous différents éclairages. Vérifier la tension directe entre 1 et 260 µA, puis la sensibilité aux résistances parasites. Contrôler la polarité avant toute alimentation. Ne pas injecter de défaut inverse hors spécification. Sur une solution ultérieure, exiger des limites garanties sur les deux commandes et un essai du passage réel vers VBUS sur charge fictive. Les risques IN16, IN17, IN46 et IN47 restent ouverts.
