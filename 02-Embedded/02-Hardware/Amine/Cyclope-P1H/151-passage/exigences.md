# H151 · Critères de la copie de convergence

Conserver le schéma H150, le module WROOM, l’AXP2101, les trois TXU0104, la nomenclature et le contour H72 à quatre couches. Relier CLK2 sur la face de U601, préserver les onze voies vidéo et réserver In1 à la masse.

| Allocation | Preuve attendue | Situation |
|---|---|---|
| HW F3 | R113.2 et U601.11 sur le même cuivre, réseau RC local, sans via | Vérifié dans Liaisons et Reseaux |
| HW F3 | V33 à 0,18 et 0,30 mm au moins au niveau de H148 | 26 sur 28 à 0,18 mm et 22 sur 28 à 0,30 mm, identiques au témoin H148 |
| HW et firmware | Ordre ARM38, CLR2_N, CLK1, CLK2 et RUN maîtrisé même en charge seule et en défaut | Modèle RC partiel, mesures à faire |
| Mécanique | Conserver l’accès au verrou de J2 et à J3, à la nappe et aux 30 sondes | Projection uniquement, TP25 passe en face avant |
| Industrialisation | Vérifier les distances de masque, les repères et le montage de R13 remis à 0° | Ouvert |

Sur prototype autorisé, vérifier les fronts au droit de U601, le déclenchement et la remise à zéro sur rampes lentes et répétées, la charge USB seule et la reprise du watchdog. Mesurer la chute de tension au WROOM en émission avec caméra. Les seuils de mesure de la simulation servent à comparer les cas. La conformité des entrées de U601 demande les limites constructeur et des mesures.

Les contraintes système de la [spécification](../49-specification/README.md) restent applicables, y compris les 50 g tout compris et la protection ESD. Aucun accord de fabrication.

## Contrôle de la distribution

Comparer les mêmes 28 vias sur les trois révisions. Conserver la correspondance des deux vias déplacés de U601. Mesurer séparément la largeur géométrique et la résistance estimée de la zone. La chute de tension de la carte entière et les points chauds restent à vérifier à la charge maximale. Vérifier la marge disponible au WROOM sur batterie basse.

## Essai de passage GPIO12

Sur des copies distinctes, vérifier une piste de 0,13 mm sur In2 entre X 104,60 et 107,05 mm à Y 81,05 mm. Signaler les violations ajoutées au DRC. La piste d’essai reste absente du PCB conservé. Une décision produit demande une liaison continue de U4.20 à U110.3, des retours de masse maîtrisés et le contrôle de V33 sur tout le tracé. H150 reste la référence.
