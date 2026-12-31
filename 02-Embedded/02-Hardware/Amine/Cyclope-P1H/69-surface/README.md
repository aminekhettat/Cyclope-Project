# H69 · Surface à réserver pour la sérigraphie

**Décision avant routage.** Garder chaque repère, toutes les sécurités et les dimensions de la coque. La réserve de place est insuffisante sous les hypothèses étudiées, même en renumérotant les composants. La [correspondance proposée](correspondance.csv) reste une étude. Aucun repère du projet n’a changé.

[Exigences](exigences.md) · [Liste des empreintes](empreintes.csv) · [Largeurs de texte](largeurs.csv) · [Calcul sur contour](contour.csv) · [AMDEC](AMDEC.csv)

## Combien manque-t-il ?

La projection [H68](../68-isolement-usb/README.md) comporte 120 composants, deux options et 31 points de test. Ajouter BLIND SYSTEMS, Cyclope GEN3 et REV P1H. Le logo blanc sans fond attend une place disponible. Le bilan ne comprend ni son dessin ni les fonctions USB encore à décider en H66.

| Hypothèse | Repères | Réserve des empreintes | Réserve des inscriptions | Surface manquante |
|---|---:|---:|---:|---:|
| H60 deux fronts | 146 | 1 192,59 mm² | 543,70 mm² | 88,09 mm² |
| H60, repères compacts issus de H68 | 146 | 1 192,59 mm² | 496,20 mm² | 40,59 mm² |
| H68 | 153 | 1 211,67 mm² | 573,76 mm² | 137,23 mm² |
| H68, repères compacts | 153 | 1 211,67 mm² | 520,84 mm² | 84,32 mm² |

Surface brute sur deux faces de 1 648,2 mm² avec l’extension locale de 18 × 1,45 mm. Les [essais H20](../20-module/tolerances.csv) donnent encore un jeu minimal optimisé de −0,075 mm au profil cible. Ce contour sert à tester une hypothèse généreuse. Le rectangle strict de 42 × 19 mm offre 1 596 mm² et [échoue déjà sur les pastilles de U4](../19-monocarte/README.md). Le [bilan brut](bilan.csv) inclut les comparaisons avant découpage des rectangles au bord de carte.

### Méthode et limites

- Pour U4, J1, J2, SW1 à SW3 et D9, conserver la position P1E, intersecter les réservations avec le contour et réunir les surfaces par face. Inclure la projection RFQ de l’antenne sur les deux faces. Les autres pièces restent libres. Les coordonnées du témoin ne valent pas validation ergonomique.
- Lire les dimensions KiCad sur le témoin et les projections archivées de même code. Réserver 1,6 × 1,6 mm à Q601 en attendant l’empreinte définitive du [DFN1010B-6](https://www.nexperia.com/product/PMDXB600UNE). Utiliser le SOT-353 pour [U161](https://assets.nexperia.com/documents/data_sheet/74LVC1G08.pdf). Les points de test réservent seulement le carré de 1 mm de côté englobant leur cuivre.
- Les rectangles KiCad englobent parfois des espaces vides et des contours de courtoisie. Inversement, les jeux de sonde, la nappe, la fixation, les dégagements RF supplémentaires, les vias et les tolérances de montage consommeront de la place. Le déficit indique un risque de placement. Il ne prouve pas l’impossibilité de chaque disposition.
- Avant de réduire une fonction, mesurer les zones utilisables à l’intérieur des rectangles de J2 et J1, qui occupent respectivement 144,29 et 101,23 mm² bruts. Distinguer enveloppe du corps, actionnement, accès fiche, ouverture de masque et mouvement de nappe. Vérifier ensuite les distances entre chaque texte et son composant en vue assemblée.

## Préserver la lisibilité

Le [guide JLCPCB](https://jlcpcb.com/help/article/instructions-for-ordering) demande une hauteur de 1 mm, un trait de 0,15 mm et 0,15 mm entre lettres pour une impression lisible. Le [balayage de onze largeurs](textes.csv) mesure la distance minimale entre segments de deux caractères successifs de la police KiCad, moins le diamètre du trait. À largeur et hauteur de 1 mm, L1, SW3, BLIND SYSTEMS et REV P1H présentent moins de 0,15 mm de jeu. Le choix individuel impose au moins 0,155 mm calculé. Chaque rectangle d’encre reçoit 0,075 mm par côté pour espacer les textes. Cette marge concerne les textes entre eux. Vérifier séparément le dégagement du masque.

La variante compacte remplace les 38 indices à trois chiffres par des numéros libres dans leur famille. Elle conserve tous les identifiants TP, les mentions produit et les repères à un ou deux chiffres. Elle évite toute troncature. Si l’annotation est retenue, l’appliquer au schéma avant transfert vers le PCB, mettre à jour nomenclature et documents de test, puis contrôler la parité. Aucun nom de signal dans les inscriptions.

## Vérification KiCad

Les [quatre exports éphémères](gerber.csv) comparent chaque segment à la géométrie attendue sur les faces avant et arrière, y compris le miroir. Les 156 inscriptions sont testées intégralement sur chaque face d’une planche de métrologie. Les Gerber de la version initiale contiennent 5 865 segments par face, les compacts 5 114. Écart maximal de coordonnées de 1 nm, lié à l’arrondi numérique. Cette précision ne décrit pas l’impression en usine. Il n’y a aucune empreinte physique sur la planche. La soustraction du masque ne pourra être validée que sur le PCB final.

Depuis ce dossier, lancer `python3 -B gerber.py` avec KiCad 9.0.8, pcbnew, les bibliothèques KiCad et Shapely 2.2.0. Le script régénère les tableaux et vérifie les sorties du traceur. Aucune modification électrique, aucun fichier de fabrication livré.
