# H338 · Masse et assemblage de H333

La géométrie provient de [la monocarte remplie](../333-angle/Correction/Cyclope.kicad_pcb). Le plafond du produit est de 50 g tout compris, incertitude incluse. Le calcul conserve la décomposition de [H267](../267-masse/README.md) et remplace les surfaces de métal de chaque face et les parois des perçages. Le scénario X5.5 dépasse le gabarit d’origine de 5,5 × 1 × 1 mm. Toute utilisation de cette coque suppose un arbitrage préalable.

Sous jetable.py à priorité basse, utiliser `bash recalcul.sh`. Le premier contrôle compare les champs de la [BOM](BOM.csv) aux instances KiCad. Le second recalcule les jeux et les surfaces internes. Une seconde méthode reconstruit les quatre faces, en déduisant les tubes avant de sommer les volumes. Les plafonds de masse des composants et de la soudure sont les provisions de H267. Le modèle thermique [H240](../240-contact/README.md) sert de scénario de contact à puissance imposée. L’extrapolation de masse vers la petite coque ne démontre ni les jeux ni le comportement thermique.

## Masse et nomenclature

Le [contrôle](338-ensemble.txt) retrouve les 166 instances, 135 CMS avec 51 codes montés, 30 points de test et R33 non montée. En comptant R33, 83 boîtiers sont en 0402, huit en 0603 et neuf en 0805. Les 166 [repères](Reperes.csv) sont visibles dans KiCad, avec hauteur de 1 mm et trait de 0,15 mm. Vérifier la lisibilité après montage. Le stock, les conditions d’assemblage du WROOM, la pose sur les deux faces et le prémontage du pack ne sont pas confirmés.

| Cuivre interne de référence 18 µm | PCB nu | PCBA | Produit avec kit compact et 0,1 g de pesée | Marge à 50 g |
|---|---:|---:|---:|---:|
| Nominal, pack 22 g | 2,313 g | 6,666 g | 43,239 g | +6,761 g |
| Nominal, pack 24 g | 2,313 g | 6,666 g | 45,239 g | +4,761 g |
| Contour haut, pack 23 g | 2,832 g | 8,642 g | 51,061 g | −1,061 g |
| Borne pleine, pack 23 g | 3,373 g | 9,183 g | 51,603 g | −1,603 g |
| Borne pleine, pack 27 g | 3,373 g | 9,183 g | 55,603 g | −5,603 g |

La [masse du PCB](Carte.csv) est calculée sur les [quatre faces](Faces.csv) en déduisant les [parois communes](Parois.csv). La borne pleine suppose du cuivre sur toute la surface, plus les parois. Avec un pack de 23 g, même la suppression de tout le kit thermique laisserait 50,381 g à cette borne. Elle dégraderait aussi le refroidissement. Dans le modèle de [produit complet](Produit.csv), la coque seule doit rester sous 9,832 g à cette borne avec kit compact, ou le pack sous 21,397 g si les autres maxima sont maintenus. Les limites sont alternatives et conditionnelles. Exiger une pesée par poste et une preuve du maximum toutes pièces comprises.

## Intégration de la copie

La [reprojection](volumes.py) lit les enveloppes exportées du [montage H121](../121-monocarte/Volumes.csv) sans lancer Blender. Les sept positions, faces et angles des interfaces de H333 sont vérifiés par rapport à H121. Les [159 autres enveloppes](Implantation.csv) utilisent les boîtes KiCad hors texte et les hauteurs forfaitaires de H121. Les [jeux nominaux](JeuxVolumes.csv) n’indiquent pas d’intersection sur les couples contrôlés. Les tests ne couvrent pas les déformations, les tolérances de montage, les câbles, la trajectoire de la main ni toutes les paires possibles.

- Les deux connecteurs sont au dos. Entre guide J3 et verrou ouvert de J2, le jeu calculé atteint 3,50 mm. Le verrou ouvert dépasse la cavité de 1,80 mm. Prévoir le capot ouvert pour l’insertion. Le voisin du guide J3 est C18 à 0,767 mm. La réserve de longueur de la [nappe H119](../119-butee/README.md) reste limitée à 0,018 mm avant tolérances. Confirmer le côté des contacts et le brochage sur le module exact.
- Le décrochement laisse 0,60 mm à la cavité et l’antenne 0,70 mm à la paroi. La batterie est à 3,50 mm du PCB. La plaque du modèle est à 5,90 mm de l’antenne. Le jeu mécanique ne qualifie pas la radio. Vérifier la désadaptation et la portée avec pince et tête de l’utilisateur.
- Les trois touches ont 0,30 mm de jeu vers les composants voisins. J1 laisse 0,35 mm à C11. Vérifier le surmoulage du câble, le débattement des touches, la retenue des appuis et le montage de la pince PA11 à droite et à gauche sans déplacer la caméra. Le test sans outil et sans vision, les vibrations et l’étanchéité restent ouverts.
- Les [passages internes](Jeux.csv) ne présentent pas de déficit nominal. La réserve la plus faible d’un trou métallisé est de 0,000499 mm au-dessus de la règle de 0,30 mm sur U4.41. C’est une réserve de dessin. Vérifier le cumul des tolérances de perçage et d’alignement avec le fabricant avant validation.

[AMDEC](AMDEC.csv) · [Mesures CPU](ChargeCPU.csv).
