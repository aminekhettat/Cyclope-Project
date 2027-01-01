# H117 · Vérifier le sens de J2 avant toute alimentation

**Alerte d’intégration.** Pour un pli sans torsion selon la coupe RFQ et les vues arrière publiées, les rangs progressent en sens opposés. Une fois les centres alignés, le cœur du module se retrouverait entre GND et V15 avec une polarité inversée. Ne pas brancher de module alimenté sur ce témoin avant contrôle physique. La carte et la nappe ne sont actuellement pas centrées. L’hypothèse concerne leur mise en correspondance après alignement.

[Comparaison des 24 contacts](comparatif.csv) · [Blender](Rangs.blend) · [Relevé vierge](releve.csv) · [Exigences](exigences.md) · [AMDEC](AMDEC.csv)

## 1. Deux dessins de module, une même convention

| Paramètre | [IADIY DCM3M120M7 v0.9, p. 3](https://www.iadiy.com/image/catalog/IADIY/products/camera-module/fpc-dvp-camera-module/DCM3M120M7/fpc-dvp-camera-sensor-module-DCM3M120M7.pdf) | [Seeed OV3660, feuille 1](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/new-res/OV3660_Camera_Module_Specification.pdf) |
|---|---:|---:|
| Face arrière, languette en bas | 24 à gauche, 01 à droite | 24 à gauche, 01 à droite |
| Support, mm | 8 × 8 | 8 × 8 |
| Profondeur hors tout, mm | 4,25 | 5,30 |
| Longueur totale, mm | 21 | 21,20 |
| Largeur du col, mm | 6 | 6,50 |
| Languette renforcée, mm | 12,5 × 4,5 × 0,30 | 12,5 × 4 × 0,30 |
| Alimentation AVDD / DVDD / DOVDD, V | 2,8 / 1,5 / 2,8 selon p. 3 | 2,6–3 / 1,5 / 1,8 ou 2,8 |

Les fonctions des 24 positions concordent après normalisation des noms. Le contact 15 est appelé GND chez Seeed, DGND chez IADIY. Aucune preuve du raccordement interne à AGND ni du plan de retour H116. La référence Seeed ajouterait 1,05 mm en profondeur à position arrière fixe et 0,50 mm de largeur de col. [Seeed signale une transition vers l’OV5640 sur XIAO Sense](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/). Conserver le plan OV3660 comme comparaison documentaire. Aucun remplacement retenu.

Empreintes SHA-256 des plans consultés, dans l’ordre du tableau.

- IADIY `2760a3a8cff8c8a04ae6773e73abf8d36044238e511e2a82e46cc88b0f6faacc`
- Seeed `c38741e9cf0083322f73a09c53a7a3fb9a89c420700eee8849763e27019e87fa`

## 2. Transformation et vérification indépendante

Le [FH12-24S-0.5SH(55)](https://www.hirose.com/product/p/CL0586-0521-0-55) de P1E est à contacts inférieurs. Dans la [coupe](../01-faisabilite/Integration.csv), la lentille regarde vers −X. La vue arrière se prend depuis +X avec la languette dirigée vers +Y. Sa droite est donc +Z. Un quart de tour autour de −Z amène la sortie de nappe de +Y vers +X, et la face conductrice arrière de +X vers −Y, côté carte. Le sens transversal +Z reste inchangé. Le côté du cuivre paraît ainsi compatible avec le verrou inférieur. La coupe seule ne prouve ni la face métallisée ni le sens réel du composant livré.

Le [relevé pcbnew](pastilles.csv) est converti par X = x − 70 et Z = 70 − y selon H01. Après recentrage, la pastille 1 est à −5,75 mm et la 24 à +5,75 mm. Le dessin du module conduit à l’inverse. Pour un connecteur droit sans croisement interne, le rang i rencontre la pastille 25 − i. Les deux NC extrêmes restent NC. Les 22 autres fonctions diffèrent.

| Contact caméra | Fonction | Pastille témoin si centré | Réseau actuel |
|---|---|---|---|
| 2 | AGND | 23 | NC |
| 4 | AVDD | 21 | D1 |
| 10 | DVDD | 15 | GND |
| 11 | DOVDD | 14 | D6 |
| 15 | DGND | 10 | V15 |

Dans Rangs.blend, isoler la collection H117. Les deux peignes surélevés indiquent les rangs recentrés, en jaune côté flex, bleu côté carte et rouge pour chaque premier contact. Leurs positions longitudinales servent à la lecture. Elles ne définissent ni la profondeur d’insertion ni une empreinte de fabrication.

## 3. Correction à examiner

- En P1E, le centre de J2 est à Z = −2,50 mm. Le témoin H70 le place à −2,05 mm. En ramenant J2 à zéro, les ancrages s’étendent à ±8,55 mm pour un bord haut à +7 mm. Le dépassement vaut 1,55 mm. À −2,05 mm, les réserves haut et bas sont 0,50 et 1,40 mm. Étudier l’alignement du berceau et de l’ouverture optique sur cet axe dans l’enveloppe imposée. Le passage de l’objectif et l’étanchéité restent à démontrer.
- Si le croisement est confirmé, conserver la numérotation physique Hirose et corriger les affectations du symbole d’interface selon le tableau, après simulation. Ne pas tourner le connecteur de 180° sans revoir le sens d’entrée. Ne pas vriller le flex ni recâbler des NC comme retour.
- La correspondance H04 était logique. H116 reste une étude comparative de géométrie des conducteurs. Refaire les longueurs sur la future implantation. Aucun changement du produit.

## 4. Contrôle hors tension

Déconnecter batterie, USB et caméra. Utiliser un connecteur témoin identique sur un gabarit de test indépendant à 24 sorties isolées et une languette passive repérée reproduisant le sens du module. Photographier chaque face et faire confirmer le contact 1 par le fournisseur. Relever les continuités du gabarit avec un instrument adapté et vérifier l’absence de pont entre voisins. Le PCB peuplé relie les masses et ne permet pas ce test bijectif. Ne pas injecter le courant de test dans le capteur.

Copier releve.csv, remplir la colonne des pastilles observées et lancer `python3 controle.py copie.csv`. Le script reconnaît les deux ordres, signale les permutations incohérentes et refuse les données manquantes ou dupliquées. Aucun résultat ne vaut autorisation de mise sous tension. Confirmer ensuite la révision du module, le cœur externe, les rails, les niveaux et la séquence sur le montage corrigé.

Rejeu depuis ce dossier par `python3 kicad.py`, `bash cao.sh` puis `python3 controle.py`. Le script Blender vérifie l’empreinte de la source avant et après lecture et enregistre une copie séparée. Les vérifications automatisées de la feuille utilisent des données synthétiques.
