# H180 · Quelle résistance faut-il réellement atteindre sur AL1 ?

**La cible conditionnelle pour le cuivre vaut 98,96 mΩ à 20 °C**, si le commutateur vaut 175 mΩ à chaud et la boucle symétrique J2 plus nappe 40 mΩ à 25 °C. La copie [H179](../179-diagonale/README.md) atteint 125,21 mΩ. Il manque 26,25 mΩ dans le cas le plus difficile de cette grille. Aucun remplacement n’est décidé.

## Calcul inverse

Le [calcul](limites.py) part des [charges H174](../174-horloge/Grille.csv) et des [marges statiques H179](../179-diagonale/Marges.csv). Avec courant imposé, une marge signée M en mV autorise M/I en mΩ en plus de la résistance série à chaud. La référence est 175 mΩ plus 1,1965 fois la résistance AL1 à 20 °C. Cette relation suppose le régulateur maintenu au coin bas de 2,716 V. Les résistances aval et les retours du modèle sont déjà comptés. La garde DOVDD est de 2,705 V.

| Boucle à 25 °C | Section relative AL1 | RON maximum avec H179 | Cuivre nominal maximal à 20 °C si RON vaut 175 mΩ |
|---|---:|---:|---:|
| 40 mΩ | 100 % | 143,59 mΩ | 98,96 mΩ |
| 40 mΩ | 80 % | 106,14 mΩ | 79,17 mΩ |
| 80 mΩ | 100 % | 36,44 mΩ | 9,41 mΩ |
| 80 mΩ | 80 % | −1,01 mΩ | 7,53 mΩ |

Une limite négative exclut même l’interrupteur idéal avec ce cuivre. Le facteur 80 % est une pénalité uniforme sur la conductance, vias compris. Il sert à mesurer la sensibilité et ne représente pas une tolérance contractuelle. Dans les quatre cas, la contrainte dominante est l’acquittement à 24/24 MHz, 30 pF sur MCLK, activité 0,5 et sans émission. Ce point de stress n’est pas le réglage de départ 20/10 MHz.

## Lecture des fiches

À 200 mA et jusqu’à 85 °C de jonction, le [TPS22917, p. 6](https://www.ti.com/lit/ds/symlink/tps22917.pdf#page=6) publie des maxima de 175 mΩ à 1,8 V et 140 mΩ à 3,6 V. Le [TPS22916, p. 5](https://www.ti.com/lit/ds/symlink/tps22916.pdf#page=5) indique respectivement 150 et 120 mΩ. Ces points ne garantissent pas la valeur à 2,716 V et au courant de Cyclope. Les 175 mΩ historiques restent une hypothèse. La [variante H98](../98-commutateurs/README.md) change le boîtier, la commande de pente et les conditions de retour inverse. Elle ne résout pas à elle seule une boucle de 80 mΩ.

À 40 mΩ de boucle et section nominale, passer de 175 à 140 mΩ fait passer 79 à 144 configurations continues sur 144, avec seulement 85 µV de marge minimale. À section réduite, il en reste 72 à 140 mΩ. Les résultats ne comprennent pas les pointes MCLK. La colonne ALDO_min_mV est le minimum mathématique nécessaire à la charge imposée. Elle ne définit aucune consigne à écrire dans l’AXP.

[Bornes par point](Bornes.csv), [3 456 combinaisons](Etats.csv), [synthèse](Synthese.csv), [AMDEC](AMDEC.csv) et [journal CPU](ChargeCPU.csv). Reproduire sous jetable.py à priorité basse avec `python3 cpu.py limites python3 limites.py`. Aucun changement du schéma ni du routage.
