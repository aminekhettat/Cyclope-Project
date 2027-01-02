# H247 · Décalage des appels de courant sur V33

**Le test simultané sous-estime le pire pic local de U3.** Dans le calcul lent de V2, les deux rampes synchrones plafonnent à 38,43 mV. Lorsque le front U3 commence à la fin de l’impulsion radio, le pic atteint 51,67 mV en P et 50,57 mV en J à 25 % de capacité. Le budget interne de 50 mV est alors dépassé sur les deux scénarios cuivre.

## Ce qui change par rapport à H246

Le [modèle à deux ports](../246-v33/README.md) est repris sans modification des chemins de cuivre. Pour isoler le rôle des fronts, chaque rampe est suivie d’une rampe de retour symétrique sans plateau. Un triangle de 260 mA sur la radio et un de ±410 mA sur U3 représentent des perturbations incrémentales autour du point de fonctionnement. Leur durée totale est de 200 et 10 ns respectivement, puis dix fois plus pour le cas lent. Ces triangles ne reproduisent pas une trame radio ni la loi de commande du convertisseur. Les amplitudes sont des excursions absolues par rapport au point de repos.

Le [balayage](Decalages.csv) couvre treize décalages de −200 à +200 ns multipliés par le facteur de durée. Une valeur positive retarde U3. La réponse libre est examinée pendant 2 µs après le dernier front, en excluant sa limite à gauche uniquement pour cette réponse libre. Chaque groupe de 156 cas combine ces décalages, deux signes, trois fractions de capacité et deux hypothèses cuivre. Les comptages mesurent la couverture du jeu d’essais, sans signification probabiliste.

| Configuration | Pic rapide U3 / radio en mV | Pic lent U3 / radio en mV | Cas lents U3 > 50 mV |
|---|---:|---:|---:|
| H227 | 313,47 / 51,09 | 71,75 / 39,24 | 102 |
| V1 | 313,48 / 51,09 | 71,76 / 39,24 | 102 |
| V1 avec C22 seul | 313,45 / 35,03 | 71,48 / 37,57 | 102 |
| V1 avec C8 seul | 308,80 / 51,06 | 51,97 / 38,97 | 2 |
| V2 | 308,81 / 34,87 | 51,67 / 37,48 | 2 |

[Comparaison](Comparaison.csv). Les maxima de deux colonnes peuvent venir de cas différents. C22 seul réduit les 156 pics radio rapides de 13,52 mV au minimum face à V1. Pour les fronts lents, le gain radio disparaît dans 18 cas et la dégradation atteint 0,553 mV. Les cinq configurations dépassent 50 mV sur U3 dans tous les cas rapides.

## Vérification numérique

Le solveur conserve la contrainte de courant aux ports à moins de 0,1 µA et retrouve les 60 valeurs radio de H246 sans excitation U3 à 0,005 mV près sur la rampe initiale. La différence maximale des pics entre pas de 0,5 et 0,25 ns est de 0,00343 mV. Les deux limites de tension sont évaluées à chaque rupture de pente. Le [bilan énergétique](Energie.csv) de chaque excitation unitaire vérifie que le travail imposé égale les pertes résistives et la variation d’énergie stockée sur 6 µs. L’écart relatif maximal atteint 0,00187 %. Ces contrôles ne quantifient pas les incertitudes physiques du modèle.
