# H247 · Décalage des appels de courant sur V33

**Résultats historiques.** Utiliser [H270](../270-retour/README.md) pour les valeurs corrigées du retour U4 vers U3.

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

## Décalage critique entre deux points de la grille

**Ajouter un essai à +95 ns.** Le maximum rapide du WROOM sur V1 atteint 55,37 mV à ce retard de U3, alors que le balayage précédent plafonnait à 51,09 mV. Dans le même cas J, capacités à 25 % et courant positif, C22 seul ramène ce pic à 39,19 mV. Si seul C22 descend à 10 % de sa valeur nominale pendant que les autres condensateurs restent à 25 %, le pic remonte à 49,06 mV. La réserve de 0,94 mV est trop faible pour conclure sans caractériser la pièce. À front lent et 10 % sur C22, le pire pic radio atteint 40,39 mV contre 39,37 mV sur V1.

Sur V2, le cas lent P à 25 % atteint au moins 52,40 mV à U3 avec un retard de 2 412,25 ns. La borne du calcul discret est de 52,46 mV. En réduisant les deux nouvelles capacités V33 à 10 %, le même type d’essai donne 57,91 mV à 2 472 ns. Le surcroît de capacité ne garantit donc pas la marge locale du régulateur.

[Enveloppes](Enveloppe.csv) et [synthèse](Sensibilite.csv). Par linéarité, pour chaque port et chaque signe, la somme des deux maxima individuels borne la crête positive à décalage quelconque. Même calcul sur les deux minima pour la crête négative. Le plus grand module est retenu. L’alignement des extrema construit un retard témoin. En cas de limites de côtés différents, le calcul revient d’un pas pour la contribution observée à gauche et prend les deux contributions du côté droit. Les échantillons antérieurs à l’excitation sont nuls. Le retard est positif si U3 est plus tardif. Le champ lie représente une fraction de capacité identique pour toutes les références. Les autres cas fixent séparément la fraction des seuls nouveaux 1 µF.

La borne concerne les couples d’échantillons contenus dans les 6 µs de réponse individuelle, au pas de 0,25 ns. Elle ne s’étend ni au temps continu ni à un train d’impulsions périodiques. Les 432 enveloppes incluent les deux ports, les deux signes et les sensibilités de capacité. Pour les fractions liées, toutes les crêtes des treize retards sont sous la borne à la précision des fichiers. Les incertitudes de chemin, de charge, de capacité et de modèle actif dominent le pas numérique. Ne pas additionner ces résultats à ceux du [banc à commutation](../248-commutation/README.md).

Rejouer dans ce dossier avec jetable.py à priorité basse, successivement sous python3 cpu.py avec un libellé distinct, les commandes python3 impulsions.py, python3 comparer.py, python3 enveloppe.py puis python3 synthese.py.
