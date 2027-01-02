# H341 · USB de H333

Comparer les quatre trajets au [banc H260](../260-usb/README.md). Le calcul suit les pistes utiles de J1 à U4 via R19 ou R20. Les deux sens d’insertion ont des embranchements différents. La projection utilise In1 GND sous F.Cu et In2 V33 sous B.Cu. Une surface V33 ne garantit pas la continuité d’un retour à la masse. Le rayon retiré de 0,352 mm autour des vias de signal est conservé pour la comparaison. Les impédances de ligne et les terminaisons du modèle sont imposées. La simulation modale de la self éventuelle ne modifie aucun composant. Reproduire sous garde CPU avec `bash recalcul.sh`.

## Résultat

| Sens d’insertion | D+ vers U4.14 | D− vers U4.13 | Écart sur H333 | Écart sur H227 |
|---|---:|---:|---:|---:|
| A | 38,860 mm | 44,656 mm | 5,796 mm | 5,433 mm |
| B | 36,220 mm | 43,796 mm | 7,576 mm | 7,213 mm |

Chaque [trajet](Trajets.csv) utilise trois transitions sur D+ et cinq sur D−. À 6 ps/mm, les écarts représentent environ 35 et 45 ps de propagation géométrique. La somme des longueurs du réseau y compris branches ne donne pas cette valeur. Les [dérivations](Derivations.csv) vers D1 atteignent 5,462 mm. La projection de D+ hors plan local dépasse 22 mm selon les deux orientations. Le [second via de masse le plus proche](Retours.csv) se trouve jusqu’à 3,912 mm du via de signal. Vérifier l’impédance et le retour sur l’empilage réel, la programmation d’une carte vierge et le débogage dans les deux orientations.

Le [modèle modal](Conversion.csv) compte 192 réponses. À 240 MHz en sens A avec 45 Ω communs, le [filtre théorique](Insertion.csv) réduit le transfert commun pur de 6,99 dB mais augmente de 4,73 dB la composante commune issue du différentiel en émission. La fréquence sert à étudier les fronts. Aucun ajout n’est retenu sans mesure du câble, des retours et des transitoires résiduels.

Le [premier essai de graphe](Diagnostic.txt) exigeait que le centre de chaque via coïncide avec une extrémité de piste. La correction [projette le centre sur l’axe](Projections.csv) uniquement pour les couches raccordées vérifiées en H333 et exige un recouvrement positif. Les raccords à l’intérieur des anneaux sont comptés avec les accès aux pastilles. Le graphe utilise un compteur pour départager les chemins à égalité. Les [journaux](ChargeCPU.csv) distinguent l’erreur initiale du calcul complet. Aucun changement de routage.

[AMDEC](AMDEC.csv).
