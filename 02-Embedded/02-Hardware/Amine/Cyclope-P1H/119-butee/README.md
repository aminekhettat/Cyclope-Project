# H119 · Positionner la butée de J2

**Décision de maquette.** Écarter le centre X = 14 mm de H118 pour la nappe IADIY de 21 mm dans le trajet étudié. Essayer X = 16,55 et Z = −2,25 mm avec la caméra décalée de −1,508 mm en Y et −2,25 mm en Z par rapport à la RFQ. Le modèle garde le rayon nominal de 2 mm. La réserve de longueur à la borne courte tombe à 0,018 mm avant tolérances de montage. Aucun gel de cote. **Interdiction de mise sous tension maintenue** jusqu’au contrôle physique [H117](../117-module/README.md).

[Blender, variante 16,55](Plage.blend) · [Jeux](jeux_plage.csv) · [Positions](plage.csv) · [DRC](plage.rpt) · [Exigences](exigences.md) · [AMDEC](AMDEC.csv) · [Contrôles](verification.txt)

## 1. De l’empreinte au fond de la fente

Référence [Hirose FH12-24S-0.5SH(55)](https://www.hirose.com/product/p/CL0586-0521-0-55) et [dessin EDC3-150229-11](https://s3.amazonaws.com/snapeda/datasheet/FH12-24S-05SH-55-_Hirose_Electric_Co_Ltd.pdf), feuilles 1, 3 et 5. Empreinte SHA-256 du PDF consulté `1a3abf123335cb8ee809fb5f47805b5129065f50a45f6fa136ed982b590a87b6`. Les cotes entre parenthèses sont indicatives. Les deux modèles Blender utilisent des volumes reconstruits à partir de ces cotes.

- La face d’entrée du corps dans la projection B.Fab est à X du centre moins 3,4 mm. Le détail a donne 3,4 mm de cette face au fond, 4,4 mm depuis le bord extérieur du levier et 1,3 mm du fond au contact. La butée se projette donc au centre X de J2. Le contact serait à X = 15,25 mm pour la variante 16,55. La sortie du calcul à 15,40 concerne le premier témoin à 16,70.
- Côté B.Cu à Y = 4,30 mm, le bas de la nappe est à environ 0,55 mm du PCB. Avec 0,30 mm de languette, l’axe vaut Y = 5,00 mm. Dans la coupe RFQ, il était à 6 mm et le bout à X = 17,058 mm. L’erreur longitudinale à X = 14 dépasse 3 mm. La hauteur ouverte de 4,8 mm porte le levier à Y = 9,1 mm. Le flanc intérieur à 7 mm doit être dégagé. La translation minimale de séparation calculée entre les deux boîtes vaut 1,70 mm dans le gabarit fermé. Le verrou ne doit être manœuvré que capot déposé.
- Le contact 1 du plan de montage Hirose est à gauche quand l’entrée est en bas. La vue directe des pistes du flex, extrémité en haut, le place à droite. Ces deux conventions se correspondent par retournement des faces de contact. Elles ne prouvent pas le sens du module livré. Conserver la vérification des rangs de H117.

## 2. Le couple de pièces reste à qualifier

| Cote en mm | Hirose | [IADIY v0.9, p. 3](https://www.iadiy.com/image/catalog/IADIY/products/camera-module/fpc-dvp-camera-module/DCM3M120M7/fpc-dvp-camera-sensor-module-DCM3M120M7.pdf) | Lecture |
|---|---|---|---|
| Largeur du flex | 12,50 ±0,07 | 12,50 ±0,10 | Garantie insuffisante |
| Épaisseur | 0,30 ±0,05 | 0,30 ±0,03 | Plage incluse |
| Renfort | 4,50 min | 4,50 ±0,10 | Jusqu’à 0,10 de manque |
| Contact dégagé | 3,50 min | Longueur non cotée sur le dessin consulté | Obtenir la cote |

L’ouverture C vaut 12,57 à 12,67 mm. Le jeu latéral centré vaut 0,035 mm de chaque côté à largeur nominale dans la plus petite ouverture. Une languette à 12,60 peut dépasser cette ouverture de 0,03 mm. Faire confirmer également la largeur de métallisation FPC de 0,35 ±0,03 mm préconisée. Le [dessin Seeed](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/new-res/OV3660_Camera_Module_Specification.pdf) indique 3 mm dégagés et 4 mm de renfort. Ces deux cotes ne satisfont pas la recommandation Hirose. Aucun changement de fournisseur décidé.

## 3. Longueur et montage

La trajectoire part à X = 5,20, continue suivant +Y, tourne de 90° puis rejoint la butée suivant +X. Avec d et h les écarts entre extrémités, le développé vaut d + h − (2 − π/2) R. Le col droit avant pli mesure h − R. La longueur disponible vaut 21 − 8 = 13 mm avec une plage cumulée de 12,8 à 13,2. Pour les deux essais le déplacement latéral de la baie et du support est identique à celui du module.

| Essai | X de J2 | Y optique | Col droit à R = 2 | Développé minimal |
|---|---:|---:|---:|---:|
| [Premier](Insertion.blend) | 16,70 | −1,358 | 0,358 | 12,846 |
| [Préféré](Plage.blend) | 16,55 | −1,508 | 0,508 | 12,782 |

La seconde variante exige des rayons de 2,466 à 1,534 mm si le pli absorbe seul les écarts. À longueur minimale, il reste 0,042 mm de col droit. Le modèle ne prouve ni le rayon permis, ni le soulagement des efforts, ni la possibilité d’introduire les 4,4 mm de languette. Tester une insertion avant clipsage du berceau, carte et diffuseur fixes. Vérifier le verrou, les deux mains, les jeux de joint et la résistance après cycles. La paroi latérale de la baie descend à environ 0,992 mm du côté étroit. Aucune matière ajoutée dans cette translation idéale. La masse totale maximale de 50 g reste ouverte.

## 4. Projection KiCad et portée

Les huit essais partent du témoin non routé H118. Le déplacement seul à 17,06 crée 45 erreurs géométriques. Les redistributions suivantes donnent 11, 9, 6, 2 puis 3 erreurs. Les deux dernières projections à 16,70 et 16,55 donnent zéro erreur géométrique et zéro divergence de parité avec 235 connexions absentes chacune. Les dix erreurs ERC de H118 restent présentes sur le schéma inchangé. Aucun routage ni correction de rang sur produit.

Les treize références déplacées figurent dans [plage.csv](plage.csv). J3 est tourné à 0° et centré à X = 23,05 et Z = −0,70 sur B.Cu. Son guide simplifié laisse 0,70 mm à B3. Le chemin des fils reste à revoir après cette rotation. Le contrôle complémentaire de recouvrement des boîtes des pastilles de même réseau sur B.Cu écarte notamment le contact fortuit avec les traversées de masse du WROOM. Le déplacement de C17 à C19, C21 et C22 sert au contrôle géométrique. Reprendre leur proximité électrique avant implantation. Le corps simplifié de J2 reste à 2,66 mm de l’antenne. L’AMDEC radio reste ouverte.

## 5. Reproduction

Recréer D avec base.py de H118. Passer ce dossier absolu en argument à banc.py, ajuster.py, tourne.py, pivot.py, cible.py, solution.py et plage.py avec Python et pcbnew. Les copies temporaires sont indépendantes. Lancer libre.py avec D puis le nom solution.py ou plage.py en deuxième argument. Exécuter cao.py et cao_plage.py sous Blender sur la copie Axe.blend de H118, en arrière-plan avec scripts embarqués désactivés. Exécuter chaine.py et controle.py. Les coordonnées sont en millimètres. Les copies de CAO illustrent les cotes nominales sans simulation mécanique du flex.
