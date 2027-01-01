# H202 · État initial du cœur juste avant une panne

## Question

[H194](../194-reservoir/README.md) et [H201](../201-partiel/README.md) donnent la même tension initiale à C156, C18 et au module. Est-ce conservateur si le cœur débite déjà au moment où U153 perd sa régulation ?

## Banc numérique

L’[extraction](extraire.py) repart de H179, avec un port supplémentaire sur la [référence de U153](GND-0.14.csv) et un autre à la [sortie de D481](VIN_D-0.02.csv). Le modèle isole le cœur. Le retour de la source est placé sur C155.2 pour ce banc uniquement. Il ne représente ni l’impédance de toute la carte ni les autres courants de la masse. Le modèle prend le cuivre à 70 °C et la boucle J2 plus nappe à 40 mΩ à 25 °C, extrapolée à 47,074 mΩ à chaud.

Avant la panne, U153 maintient la tension choisie entre les broches 5 et 2. Le courant de repos du régulateur est négligé. Pour une charge résistive, le courant se calcule en divisant cette tension par la résistance de charge augmentée des pertes de trajet exprimées en ohms. Le [calcul](precharge.py) détermine alors les quatre tensions de condensateurs. Il traite la référence de U153.2 séparément de la masse du module. Les consignes 1,47, 1,50 et 1,53 V sont des hypothèses de sensibilité. La charge dite de 80 mA est une résistance de 18,75 Ω. Le courant effectif varie avec la tension.

Au début du défaut, la source est ouverte et la charge reste connectée. Le courant entre l’entrée et la sortie passe dans une résistance hypothétique de 1, 10 ou 100 Ω. Le calcul reprend la matrice de [H194](../194-reservoir/charge.py). Il vérifie la conservation de charge à vide, l’état initial, puis certains points par exponentielle matricielle directe. Les trois valeurs de source (2,60, 2,89 et 3,11 V) sont appliquées à D481.1 avant le défaut. Dans le témoin uniforme, C155 démarre directement à cette tension et toutes les sorties à la consigne.

Les limites de [H193](../193-transfert/README.md) s’appliquent. Un dépassement de 1,575 V signale une sortie de la plage de fonctionnement. Les résultats ne prédisent ni une destruction ni une probabilité de panne. Ils excluent le maintien de la source, les inductances et les protections du capteur.

Pour reproduire après H201, utiliser sous jetable.py à priorité basse `bash suite.sh` puis `python3 cpu.py precharge python3 precharge.py`. [Journal CPU](ChargeCPU.csv).

## Résultats

**L’état uniforme surestime ou égale le pic sur les [1 458 essais](Pics.csv). Il peut masquer la différence entre les cartes.** Le [bilan](Bilan.csv) distingue les conditions initiales. À 1,50 V de consigne et 18,75 Ω de charge, les résultats sont les suivants.

| Carte | Courant initial | Tension initiale au module | Pics > 1,575 V avec état uniforme | Avec précharge calculée |
|---|---:|---:|---:|---:|
| H179 | 78,99 mA | 1,4810 V | 18/54 | 16/54 |
| H198 | 79,24 mA | 1,4858 V | 20/54 | 18/54 |
| H201 | 79,08 mA | 1,4828 V | 18/54 | 18/54 |

Les [cinq changements de classification](Bascules.csv) comprennent deux cas communs à H201 et H198 par rapport à H179. Avec 3,11 V de source, 0,47 µF sur C155, 4,7 µF au module et 1 Ω de défaut, le pic atteint 1,57451 V sur H179 et 1,57666 V sur H201. Les deux maillages diffèrent de moins de 10 µV sur les pics à cette charge. Cette précision numérique ne couvre pas les tolérances de composant.

Le contrôle initial a révélé une boucle de nappe comptée deux fois dans le témoin uniforme. Le calcul corrigé transmet uniquement la matrice de carte à la fonction H194 qui ajoute la nappe. L’[audit](../203-revue/audit.py) recoupe les 486 pics uniformes à 1,50 V avec les tables originales. Maintenir le risque [AMDEC](AMDEC.csv) ouvert.
