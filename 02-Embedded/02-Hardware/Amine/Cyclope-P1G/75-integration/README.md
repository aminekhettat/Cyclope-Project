# F3, F5, F6, F7 et F8 · Placer la surveillance au dos des touches

**Retenir pour essai d’intégration sur faux pack.** Le circuit du lot 73 occupe le verso de la carte 21. Le contour extérieur, les trois touches et la position de la cellule sont conservés. Une carte séparée de 18 × 12 mm disparaît de cette configuration. Il reste à qualifier le faisceau, la flexion sous les doigts et le jeu sur cellule dilatée. Ne pas lancer en fabrication.

[Projet KiCad](KiCad/Touches.kicad_pro) · [Schéma](Touches.pdf) · [Assemblage Blender](Cyclope-Commandes.blend) · [Nomenclature groupée](ensemble.csv)

![Projection du verso et coupe au droit du chien de garde](integration.svg)

## 1. Choix de la carte

La zone avant qui paraissait libre à proximité de J1 sur la [carte principale 72](../72-reset/README.md) contient des traversées USB. L’autre bande au bord du circuit appartient à la zone d’occupation de U4. Réutiliser le dos du circuit de commande évite de dérouter ces deux interfaces. Cette solution introduit un assemblage double face et quatre conducteurs. Elle exige de vérifier les retours de courant ESD, la solidité de la platine et le trajet des fils en sortie.

Les [contrôles](controle.py) retrouvent les coordonnées, orientations et réseaux de toutes les empreintes antérieures ainsi que les 53 éléments de piste et vias vus sur F.Cu. Les zones de masse ont été remplies à nouveau. Les 21 connexions du [chien de garde 73](../73-veille/README.md) sont vérifiées. R1 et R2 du banc deviennent R11 et R12 sur cette carte. [ERC](erc.rpt), [DRC et parité](drc.rpt) sans anomalie. Les règles du projet imposent 0,16 mm d’isolement et 0,50 mm du cuivre au bord. Les nouvelles pistes mesurent 0,20 mm de large.

La configuration groupée comprend la principale Marge 72, le verrou et les deux sondes 67 et cette carte, soit 200 positions achetées et 62 codes. Les six ajouts réutilisent les [références JLCPCB du banc](../73-veille/catalogue.csv). Les fils, fixations, protections mécaniques et éventuelle résistance de départ du signal restent hors de ce total.

|Pastille au verso|Raccordement de banc|Précaution|
|---|---|---|
|J11, 3V|V33 commuté|Ne pas utiliser SYS ou le 5 V USB|
|J12, G|Masse de la principale|Conserver aussi les retours de J1 pour les touches|
|J13, W|GPIO38, signal LED_CMD sur TP21|Prévoir un amortissement à la source et interdire tout autre clignotement|
|J14, M|MR_N vers TP44|Vérifier la continuité jusqu’au verrou et le niveau haut au repos|

## 2. Vérifier la mécanique

Le [script Blender](assemblage.py) part du lot 66 et utilise les [enveloppes placées par KiCad](corps.csv). Les condensateurs et les plages J11 et J14 rencontraient les longerons. Quatre dégagements locaux permettent de conserver le plan des boutons. Un passage supplémentaire dans la cloison intérieure réserve quatre fils de diamètre 0,44 mm de X = 50 mm jusqu’aux soudures. Aucune ouverture extérieure supplémentaire. La zone mince entre les deux ouvertures de cloison mesure environ 0,5 mm et nécessite un essai de fabrication et de flexion.

Les triangles des nouveaux volumes ne coupent pas ceux des autres éléments vérifiés. Les raccordements depuis X = 50 mm vers la principale, rayons de pliage, adhésif et reprise d’effort restent à concevoir. Les [jeux](jeux.csv) sont calculés suivant Z en soustrayant la hauteur réservée à l’espace entre carte et cellule. Le déplacement cumulé admissible avant contact géométrique vaut seulement 1,05 mm sous U1 et U2. Une perte de 1,5 mm produit 0,45 mm d’interférence.

Sur mannequin, utiliser un gabarit isolant représentant l’épaisseur maximale du pack fournisseur, son maintien et le déplacement sous vibration. Mesurer la flèche sous chaque touche et sous deux touches simultanées. Vérifier le retour des contacts et l’absence de transfert d’effort sur la cellule avant et après vieillissement. Répéter ensuite les essais de projection, de vibration et d’immunité du [lot 02](../02-esd/README.md) pour les points accessibles concernés.

## 3. Essais LTspice

[Couplage vers PB](couplage75.cir) · [96 mesures](couplage.csv) · [Liaison de surveillance](liaison75.cir) · [72 mesures](liaison.csv) · [Synthèse](bilan.txt)

Les capacités mutuelles de 1, 5 ou 20 pF sont exploratoires. Les fronts de V33, WDI et MR_N perturbent le câble PB avec un film conducteur vers V33. À 10 kΩ, le minimum au repos vaut 2,711 V et le maximum pendant l’appui 0,512 V par excès. À 100 Ω, les enveloppes des deux états se chevauchent. Le modèle ne simule ni toute la logique d’appui ni la décharge IEC. IN3 reste ouvert.

Le second banc prolonge le [lot 74](../74-vigilance/README.md) avec inductance de 40 à 180 nH, capacité de 50 pF, décalage de masse de ±0,2 V ou nul et fronts de 5 ou 30 ns. Les plateaux satisfont les seuils dans les 72 cas. Sans résistance série, 17 cas sur 36 franchissent les bornes −0,3 V ou V33 + 0,3 V du [STWD100](https://www.st.com/resource/en/datasheet/stwd100.pdf). Avec 68 Ω au départ, aucun sur 36. La tension minimale calculée est −0,209 V. Modèle linéaire sans protection interne, à confronter à l’oscilloscope. La résistance au départ n’est pas implantée sur la principale 72. R1 de la carte de touches appartient à PB et doit rester en place.

## Reproduire

Depuis ce dossier, lancer bash verifier.sh avec KiCad 9, Python pcbnew et Blender. Rejouer les deux .cir en mode batch sous LTspice puis lancer python3 bilan.py. Les fichiers de simulation et les [journaux PB](couplage75.log) et [WDI](liaison75.log) sont fournis. Les contrôles numériques ne qualifient ni le produit porté ni l’étanchéité.
