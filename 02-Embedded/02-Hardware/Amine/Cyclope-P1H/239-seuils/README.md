# H239 · Batterie basse et surveillance de la caméra

**Décision — garder H227 en étude.** À 3,32 V à vide et 140 mΩ de cellule, aucun des 72 cas J sans émission n’atteint SYS = 3,20 V. Le cuivre historique en admettait 70. À 3,70 V à vide, SYS tient dans les 576 cas J et P, mais 497 profils restent sous la cible IO de 2,705 V en continu. La surveillance de SYS seule ne permet donc pas d’autoriser la caméra. Aucun seuil du firmware modifié.

## Deux limites distinctes

Les [864 points de frontière](Frontiere.csv) reprennent les 144 charges H174 sur deux résistances de cellule et trois jeux de cuivre. Ref reproduit les 288 lignes de [H206](../206-batterie/Limites.csv). J et P utilisent les matrices de [H232](../232-courant/README.md) à 70 °C sur H227. Ce sont des hypothèses dimensionnelles, sans garantie du fabricant. Les [extrema](Bilan.csv) de chaque colonne peuvent provenir de profils différents.

| Cuivre | Cellule | Source minimale couvrant les 72 profils sans TX / avec TX | SYS juste avant TX à la frontière, profil fixe / variable |
|---|---:|---:|---:|
| J | 140 mΩ | 3,33387 / 3,48494 V | 3,35610 / 3,36366 V |
| J | 400 mΩ | 3,40885 / 3,64446 V | 3,44772 / 3,45948 V |
| P | 140 mΩ | 3,32002 / 3,45516 V | 3,33917 / 3,34595 V |
| P | 400 mΩ | 3,39495 / 3,61443 V | 3,43000 / 3,44099 V |

Les colonnes source sont des tensions équivalentes **à vide** pour atteindre 3,20 V sur SYS, à résistance de cellule donnée. Elles ne constituent ni des seuils de coupure du pack ni une estimation d’autonomie. La colonne de droite donne le SYS encore observable avant que l’émission l’abaisse à 3,20 V. Pour chaque profil initial, les [deux transitions](AvantTX.csv) visent successivement le même profil puis celui qui demande la source la plus haute. Le modèle à puissance constante est croissant en tension sur sa branche stable. Les deux maxima Ref recoupent les transitions exhaustives [H208](../208-rebond/Bilan.csv). Les deux lignes peuvent coïncider.

Pour J à 400 mΩ, une mesure avant émission de 3,460 V avec une incertitude de ±5 mV pourrait correspondre à seulement 3,455 V. À profil variable, le minimum entier affiché qui dépasse la frontière calculée avec cette seule incertitude vaut 3,465 V. Il reste à ajouter la dispersion du pack, les transitoires et la latence. Aucune reprise automatique après remontée de SYS.

### Marges à SYS = 3,20 V

Le calcul fixe le courant du convertisseur en résolvant sa puissance puis recoupe par itération des chutes et retours. Les tensions sont recalculées à 1 µV au-dessus de la frontière source. En J, la pointe stationnaire atteint 614 mA à la batterie. Les minima sont 3,170 V à l’entrée des ALDO, 3,053 V au WROOM, 2,689 V analogique et 1,441 V cœur. Les deux derniers gardent respectivement 84 et 11 mV face aux cibles 2,605 et 1,430 V. IO descend à 2,70111 V et la logique à 2,70451 V. En P, IO descend à 2,70344 V. La colonne AL1_requis_V translate le déficit à courant fixé. Il faudrait au moins 2,71989 V en J et 2,71757 V en P à la source AL1 au pire cas continu, avant dispersion dynamique. Cela ne justifie aucune hausse de consigne. Il faut garantir le maximum admissible au module à vide et contrôler les fronts.

Les charges fixes de 12,8 mA IO, 35 mA AV et 80 mA cœur, les résistances de 175 mΩ, les deux branches de 20 mΩ à 25 °C et l’acquittement distant suivent H206. Les profils sous 3,20 V maintiennent artificiellement les charges pour calculer SYS. Aucune sortie du PMIC n’y est créditée. La température, l’inductance et la réaction du PMIC ne sont pas simulées en dynamique. Les quatre points de [H236](../236-marge-io/Chutes.csv) à 3,70 V et 140 mΩ sont recoupés à 0,1 µV près.

## Essai du séquenceur sur hôte

Le [banc C++](essais.cpp) réutilise le séquenceur H209 et le démarrage de son banc avec mesures conformes. Après passage en vidéo il remplace SYS et les trois lectures aval par les [576 points continus](Capture.csv) à 3,70 V. Les ADC amont restent simulés conformes. La logique des traducteurs n’est pas observée par ce logiciel. Les trois biais testés sur les voies aval sont la borne entière basse, l’arrondi au millivolt et la borne entière haute dans ±5 mV. Ils ne décrivent aucune distribution statistique.

| Cuivre | Profils sous 2,705 V | Vidéo maintenue, lecture basse / arrondie / haute | Dont sous 2,705 V avec arrondi |
|---|---:|---:|---:|
| J | 288 / 288 | 0 / 0 / 288 | 0 |
| P | 209 / 288 | 0 / 97 / 288 | 18 |

Les [1 728 essais](Observations.csv) montrent 1 055 coupures avec les trois commandes, sans réactivation après vingt demandes par défaut. Les [comptages](Surveillance.csv) distinguent la garde interne de la limite basse. Un affichage de 2,705 V avec ±5 mV garantit seulement 2,700 V. Pour garantir réellement 2,705 V avec cette précision, il faudrait lire au moins 2,710 V. Cette condition accroîtrait les refus sans corriger la chute. Aucun cas accepté du banc ne descend sous 2,700 V. Les charges agrégées plus sévères de H232 et les minima dynamiques H236 restent à examiner séparément.

**Limite matérielle.** H227 ne fournit pas les trois retours différentiels aval supposés par le banc. L’essai couvre la réaction logicielle à une lecture, sans prouver la détection physique, le délai de coupure ni la stabilité au démarrage. Mesurer simultanément les deux extrémités de U151, le retour du module, SYS et la batterie sous charge. L’arbitrage sur la surveillance aval reste ouvert. [AMDEC](AMDEC.csv).

## Reproduction

Sous jetable.py à priorité basse, depuis ce répertoire, exécuter `python3 cpu.py rails python3 frontiere.py`, puis `bash suite.sh` et `python3 cpu.py verification python3 verifier.py`. Le binaire temporaire C++17 utilise les contrôles de comportement indéfini. Le [journal CPU](ChargeCPU.csv) enregistre chaque admission et le suivi. Aucune modification du firmware embarqué ni des fichiers KiCad.
