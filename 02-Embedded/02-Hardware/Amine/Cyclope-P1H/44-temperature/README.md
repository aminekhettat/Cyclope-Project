# H44 · Protection thermique autonome avant programmation

**Variante écartée pour intégration.** La seconde sonde démontre l'effet du retour de masse. Dans l'enveloppe imposée, son connecteur et son faisceau interfèrent avec la carte. La priorité reste un profil usine AXP2101 démontré sur pack réel [H43](../43-profil/README.md).

## Fonction et allocation

Le fabricant du pack protégé poserait une seconde MF55 103F3950 isolée sur la cellule. La première sonde reste reliée à TS. J3 reçoit BAT+, TS, BAT−, mesure et retour dédié à la masse analogique sur carte. Vérifier le sens côté faisceau avant toute commande. Un TMP390 sur le circuit imprimé ne donne aucune borne sur l'écart à la cellule. Son alimentation sur USB brut poserait aussi un problème de surtension.

[Schéma expérimental](Signal.pdf). Le [TPS3701](https://www.ti.com/lit/ds/symlink/tps3701.pdf) surveille les deux extrémités de R442. Quand la CTN chauffe, sa résistance baisse et INA passe sous 400 mV. À froid INB franchit le seuil haut. Chaque sortie peut tirer UV vers la masse via R446 pour interdire la charge au [TPS25947](https://www.ti.com/lit/ds/symlink/tps25947.pdf). Le logiciel ne peut pas forcer l'autorisation. USB5 est en amont du fusible électronique. Cette chaîne ne verrouille ni SYS ni EN du TPS63802. Elle ne surveille pas la décharge sur batterie.

La [LM4040A25](https://www.ti.com/lit/ds/symlink/lm4040.pdf) fixe le pont à 2,5 V. À 3,75 V, (3,75−2,528)/10,1 kΩ moins 2,528/74,745 kΩ donne 87 µA disponibles pour 80 µA requis, hors transitoires. À 24 V, R443 dissiperait 47 mW, d'où le 0805. Le pont R4/R16 seul donnerait 6,88 V à UV à 24 V, au-delà de 6,5 V absolus. Vérifier le résiduel TVS et les tensions admissibles avant essai. C36 partagé suppose un placement très proche. Inclure la consommation sur VBUS avant négociation dans H03.

## Résultats LTspice et limites

328 cas comportementaux. Les courbes CTN de H35, les seuils et délais imposés remplacent les modèles silicium. Aucun courant réel de charge ni démarrage du processeur déduit de ces simulations.

* [192 balayages](fenetre.csv) avec bornes CTN et vieillissement ±3 %, résistances ±1 %, référence 2,472 à 2,528 V et biais corrélés ±25 nA. Pour 96 retours dédiés, coupure froide de 15,25 à 18,64 °C et chaude de 36,10 à 42,96 °C. Reprise théorique de 16,31 à 19,30 °C et de 34,57 à 40,07 °C. À 35 °C ambiants, la marge avant inhibition peut être limitée à 1,10 °C. À +35 mV de retour partagé, 69 cas sur 96 permettent encore la charge à 45 °C au seuil défavorable. Maximum 49,47 °C. Restent à mesurer le retard thermique et le gradient cellule/sonde.
* [120 transitoires](demarrage.csv). Options 0 sans retard, 1 avec 1 kΩ, 2 avec 2,2 kΩ. Capacité effective supposée 70 ou 220 nF. Défaut présent au premier branchement sur UV ou apparu durant le débranchement sur UV2. Attente 155 µs typique ou 600 µs de stress après la rampe, sans maximum garanti. Sur 32 essais de défaut par option, le seuil possible de 1,183 V est atteint 32 fois sans retard au premier branchement et zéro fois avec chaque RC. Après 5 ms, chaque RC évite les 16 franchissements. Après 20 µs, les 16 persistent pour chaque RC. Le condensateur reste chargé. Le témoin sain dépasse 1,223 V en régime établi. Crête calculée dans R447 (copie de R446) proche de 3,77 mA avec 50 Ω de sortie supposés. Vérifier le vrai comportement lors des creux de VBUS et le délai de coupure de U2.
* [16 essais continus](defaut.csv) sous 4,75 et 5,5 V. Cas 0 sain. Les cas 1 à 4 (CTN ouverte ou court-circuitée, référence ouverte ou court-circuitée à CTN 10 kΩ) inhibent. Le cas 6 simule la sortie bloquée basse. Les cas 5 et 7 laissent passer une CTN de 4 kΩ malgré le défaut chaud. Un défaut de contact thermique avec résistance plausible reste indétectable.

## Intégration et coût

[KiCad](nomenclature.csv) vérifie séparément 37 connexions de broches. ERC vierge, DRC géométrique à 0,15 et 0,20 mm et parité sans écart. Code 5 attendu pour 22 liaisons ouvertes. Projection temporaire quatre couches, sans piste, sans validation RF, ESD, thermique ou PCBA complète. Les deux ancrages MP de l'empreinte KiCad JST sont numérotés 6 et 7 pour le contrôle. [Catalogue](catalogue.csv) indicatif, disponibilité série à confirmer.

Face à Ac H37, remplacer J3 et ajouter U441, U442, R441 à R444, R446 et C444. R4, R16 et C36 déjà comptés. **126 poses et 57 codes** contre 118 et 51, hors seconde sonde du pack. Somme des rectangles en hausse de 59,66 mm². Surcoût indicatif de 2,26 à 3,99 USD hors pack, calculé sur les mêmes bornes de prix.

[Blender](Pack.blend) reprend les obstacles H35 et une enveloppe extrapolée du [JST ACH](https://www.jst.com/wp-content/uploads/2025/12/eACH-1.pdf) de 7,8 × 4,3 × 1,4 mm. [Huit interférences](jeux.csv) à position constante, dont SW3, TP14 à TP17 et les fils devant C3, D8 et J1. [540 translations](positions.csv) sans solution sur la grille et la trajectoire testées. Les nouveaux circuits ne figurent pas dans ces obstacles. Les volumes rectangulaires conservateurs ne prouvent pas une impossibilité générale.

## Reproduction dans ce répertoire

Exécuter LTspice en mode batch sur les trois .cir puis python3 controle.py. Lancer python3 schema.py puis python3 placement.py sous KiCad 9 avec pcbnew. Pour la grille lancer python3 trajet.py et python3 position.py avec NumPy. Pour le contrôle 3D exécuter Blender en arrière-plan sur la copie Integration.blend de H35 avec --disable-autoexec --python-exit-code 1 -P controle_cao.py. Le script contrôle le condensat du fichier source.
