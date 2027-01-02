# H246 · U3 et WROOM sur le même rail

**Résultats historiques.** Utiliser [H270](../270-retour/README.md) pour les valeurs corrigées du retour U4 vers U3.

**C22 mérite un essai à fronts rapides. Le gain dépend du front. H227 reste intacte.** Ce complément de [H245](../245-cem/README.md) réunit les deux banques V33 dans un seul réseau. Les cas C22 seul et C8 seul sont des hypothèses de calcul sur V1. Ils ne constituent pas deux nouvelles versions du PCB.

## Résultat

[180 simulations linéaires](Resultats.csv), soit 36 cas par configuration. Dans le tableau, cuivre J à 70 °C, capacité effective de 50 %, échelon radio de 260 mA en 100 ns et courant supplémentaire de 410 mA demandé côté U3 en 5 ns. Les deux rampes commencent ensemble. Les pics absolus peuvent être décalés.

| Configuration | Pic U3 en mV | Pic WROOM en mV | Pic de liaison en mA |
|---|---:|---:|---:|
| H227 | 310,42 | 48,74 | 36 |
| V1 | 310,43 | 48,74 | 36 |
| V1 avec C22 à 1 µF | 310,43 | 28,68 | 21 |
| V1 avec C8 à 1 µF | 308,11 | 48,90 | 37 |
| V2 | 308,11 | 29,03 | 22 |

C22 seul améliore les 18 fronts rapides face à V1, avec un gain minimum de 14,02 mV. Le pire pic radio de ces 18 cas descend à 36,05 mV. Le gain sur les fronts dix fois plus lents disparaît dans trois cas P à 50 % de capacité. La dégradation maximale atteint 0,166 mV. V2 améliore 34 cas sur 36 et en dégrade deux, de 0,205 mV au plus. Sur le port U3 le dépassement du budget de 50 mV persiste à front rapide. La banque de sortie et son trajet de retour restent prioritaires.

Le cas J à 50 % sans excitation supplémentaire de U3 donne 47,98 mV au WROOM sur V1 contre 55,53 mV avec la banque radio isolée en H245. Le franchissement du critère de 50 mV dépend donc du modèle. Mesurer aux deux ports simultanément. Conserver les formes d’onde, le déphasage des courants, les tensions différentielles et la chute continue à part.

## Méthode et limites

[Trajet H227](CheminsH227.csv) et [trajet V1](CheminsV1.csv) de U3.6 vers U4.2 puis de U4.1 vers U3.8 sur cuivre rempli. La neuvième boucle relie les huit boucles capacitives H245. Les [mutuelles H227](InductancesH227.csv) et [V1](InductancesV1.csv) sont symétriques et leurs matrices définies positives. Chaque sous-matrice de banque est recoupée avec H245. La boucle de liaison vaut 49,98 nH sous la convention géométrique H233. Sa résistance inclut le terme de retour Rradio + Rbuck − 2 Rmutuel de la matrice GND et la résistance V33. Les ports de masse H232 sont des équivalents de réseau.

Avec A la matrice d’incidence des deux ports et i les neuf courants de branche, imposer A i = I. Calculer la tension par inversion de A L⁻¹ Aᵀ puis intégrer les courants et les huit tensions de capacité par exponentielle matricielle. La liaison ne contient aucune capacité série. L’écart maximal de pic après doublement de l’échantillonnage reste inférieur à 0,00013 mV. Cette convergence renseigne sur le calcul seul.

Deux hypothèses cuivre J et P, trois fractions de capacité 25, 50 et 100 %, deux couples de durées 5/100 et 50/1 000 ns, trois excitations U3 de 0 et ±410 mA. Le signe négatif représente une injection. Le calcul s’arrête à la fin de la rampe radio. ESR de 20 mΩ et ESL de 0,5 nH par condensateur. Les pertes de trajet locales, le boîtier du WROOM, le déphasage réel, la dynamique de régulation et la réponse après les fronts restent à identifier. Aucun changement de nomenclature validé.

Rejouer sous jetable.py à priorité basse, depuis ce répertoire, avec python3 cpu.py liaisons python3 liaisons.py puis python3 cpu.py couplage python3 deuxports.py.
