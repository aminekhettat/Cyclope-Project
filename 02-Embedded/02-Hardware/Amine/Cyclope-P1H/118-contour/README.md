# H118 · Centrer J2 et l’objectif dans la coque actuelle

**Proposition pour la suite.** Placer le centre de J2 à X = 14 mm et Z = −2,25 mm. Translater la caméra, le berceau et l’ouverture de 2,25 mm vers le bas sans rotation. Cette proposition conserve la coque de 100 × 29 × 16 mm, l’orientation de l’image et le contour H70. Elle ne modifie aucun fichier produit. Le contrôle de polarité [H117](../117-module/README.md) reste impératif. Aucun essai sous tension.

[Copie Blender RFQ](Axe.blend) · [Exigences](exigences.md) · [AMDEC](AMDEC.csv) · [Comparaison](verification.txt) · [DRC à X = 14](axe14.rpt) · [ERC](erc.rpt)

## 1. Neuf projections KiCad sans routage

Le témoin [H70](../70-acces-marquage/README.md) inclut le déplacement de TP9, J3 côté J2 et le décrochement du WROOM. Le rectangle principal de 42 × 19 mm atteint localement 20,45 mm de hauteur. Les contrôles portent sur les erreurs, avec les interdictions de cuivre et de placement d’origine. Les signaux gardent les affectations témoins de H117. La parité vérifie leur cohérence documentaire et ne détecte pas une inversion physique.

| Z en mm | X en mm | Contour | Violations géométriques |
|---:|---|---|---|
| 0 | 13 | témoin | 3 |
| 0 | 12,5 / 13 / 14 | extension locale de 2,10 mm | 2 / 2 / 2 |
| −2,25 | 13 / 14 | témoin | 0 / 0 |
| −2,25 | 15 / 16 / 16,5 | témoin | 20 / 42 / 51 |

L’extension à X = 14 aurait ajouté 13,23 mm² et environ 0,031 g au nominal selon H74. Elle résout le dégagement cuivre au bord. L’ancrage et le connecteur restent dans la zone interdite du WROOM, qui débute à Z = 7,05 mm. Rejet. À Z = −2,25, le cuivre des ancrages s’étend de −10,80 à +6,30 mm. Jeux de 1,20 mm en bas et 0,70 mm en haut, pour 0,50 mm de règle au bord. À X = 15, le masque de J2 interfère notamment avec C17.

Les neuf tests de parité signalent zéro divergence. Le témoin à X = 14 et Z = −2,25 a toujours 235 connexions absentes. Les dix erreurs ERC concernent les mêmes broches de U1 que H01. Aucune correction électrique ni dérogation. L’absence de routage et la BOM partielle excluent toute conclusion de fabricabilité. L’insuffisance de surface H72 reste ouverte.

## 2. Contrôle Blender

Le centre initial de l’objectif est à Z = 0. Le modèle translate les solides CAM1, les deux côtés du cadre et les bords intérieurs de l’ouverture. La baie de 9 × 9 mm s’étend désormais de −6,75 à +2,25 mm. Les hauteurs de façade pleine sous et au-dessus de la baie valent 6,75 et 11,25 mm. Les dimensions extérieures et le volume théorique de paroi sont conservés. Le mouvement n’ajoute aucune pièce ni masse nominale dans le modèle. Le plafond de 50 g reste à démontrer au niveau du produit.

- [Cyclope-P1](Cyclope-P1.csv) et [coupe RFQ](Integration.csv) donnent 1,10 mm de J2 au flanc, 0,85 mm des contacts au flanc et 3,08 mm du gabarit J2 à l’antenne. L’écart radio H20 reste ouvert. Le jeu du flex au gabarit J2 vaut seulement 0,04 mm. Les contacts recouvrent le volume plein de J2 sur 0,05 mm.
- [Accès H77](Acces.csv) sur la variante distincte de 105,5 × 30 × 17 mm, non approuvée. Le gabarit du levier laisse 0,15 mm vers les contacts et 4,89 mm vers J3. Le corps estimé de J2 laisse 3,35 mm vers J3 et 6,95 mm vers l’aluminium. Il recouvre les contacts de 0,45 mm et le flex de 0,36 mm. Ces recouvrements de boîtes demandent la cavité réelle et la course du verrou. Ils ne prouvent ni interférence matérielle ni insertion correcte.
- X = 14 aligne les centres schématiques de la coupe et de KiCad. La face de contact, la butée, le rayon de pli, les tolérances, la tenue vibratoire, l’accès tactile, la LED et l’étanchéité restent à vérifier ensemble. La translation baisse l’origine optique de 2,25 mm. Vérifier la calibration sur mire au port réel à gauche et à droite.

## 3. Reproduction

Avec un répertoire temporaire vide de chemin absolu D, exécuter `python3 -B base.py D` puis `python3 -B projection.py D` avec pcbnew et kicad-cli. Copier le rapport erc.rpt de D. La copie de travail est dépouillée de son routage par H70. Les essais suivants restaurent le fichier temporaire initial à leur sortie. Exécuter `bash cao.sh` puis `python3 -B controle.py`. Les distances sont calculées sur boîtes englobantes en mm. Les mesures de la maquette d’accès ne s’appliquent pas directement à la coque de référence.
