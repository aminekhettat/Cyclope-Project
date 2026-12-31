# H60 · Autoriser la caméra après stabilisation et empêcher la reprise

**Décision.** Conserver la variante à deux fronts comme essai prioritaire. Elle évite la reprise sur un GPIO38 maintenu haut quand la commande du cœur retombe. Elle ne détecte pas la perte isolée du 2,8 V et ne mesure pas l’intervalle entre deux impulsions. Ces deux défauts empêchent l’intégration au schéma produit.

[Critères](exigences.md) · [Interface ESP32](interface.md) · [AMDEC](AMDEC.csv) · [Bilan économique](budget.csv) · [Repères modifiés](delta.csv)

## Principe et alternatives

Sous DOVDD, U161 [74LVC1G08](https://assets.nexperia.com/documents/data-sheet/74LVC1G08.pdf) combine GPIO11 avec RUN. Q601 [PMDXB600UNE](https://assets.nexperia.com/documents/data-sheet/PMDXB600UNE.pdf) contient deux transistors indépendants. Le premier tire RESETB à la masse sur KILL en parallèle du drain GPIO12. Le deuxième relie PWDN côté drain à GPIO13 côté source quand RUN est haut. La diode de corps est orientée de GPIO13 vers PWDN. Ne pas activer un rappel interne à 3,3 V. Un retour quand DOVDD est absent reste possible.

| Circuit d’autorisation | Fonction | Poses / codes de la projection |
|---|---|---:|
| H59 | Quatre circuits logiques avec découplage | 115 / 50 |
| [74AUP2G132](https://assets.nexperia.com/documents/data-sheet/74AUP2G132.pdf) | Deux NAND, KILL actif si le cœur ou GPIO38 n’est pas autorisé | 113 / 49 |
| [74LVC1G74](https://assets.nexperia.com/documents/data-sheet/74LVC1G74.pdf) | Un front montant après autorisation du cœur | 113 / 49 |
| [SN74HCS74](https://www.ti.com/lit/ds/symlink/sn74hcs74.pdf) | Deux fronts successifs, maintien indépendant de RESETB | 114 / 48 |

U601 est un exemplaire supplémentaire du modèle de U321, dont les deux voies sont déjà allouées. U601 fonctionne sous V33 avec C601 de 100 nF. Les deux CLK vont à GPIO38, PRE au niveau haut, CLR à la commande du cœur active haute en fonctionnement. D1 vaut 1, D2 prend Q1. RUN vaut Q1, KILL vaut le complément de Q2. Les sorties successives Q1/Q2 sont 00, 10, 11. Elles reviennent à 00 sur CLR bas. Vérifier la dispersion des horloges, la tenue des données et la récupération après CLR. Il s’agit d’une autorisation interne de la caméra, sans commande du marche-arrêt produit.

R153 et R163 de 4,7 kΩ rappellent respectivement EN et GPIO38 à la masse. R601 de 4,7 kΩ en parallèle du 2,2 kΩ de RN281 donne environ 1,5 kΩ sur PWDN. R602 de 1 kΩ ralentit seulement la grille du transistor PWDN. Les nouveaux passifs discrets sont en 0402. Tous les codes de la projection ont eu un relevé positif, avec [consultation des circuits candidats](catalogue.csv). Les prix proviennent de plusieurs relevés. À périmètre H56 avec SYS conservé, le scénario double atteint 10,95 à 18,10 USD contre 10,92 à 18,10 pour H59. Il économise une pose et deux codes face à H59, mais dépasse encore les 84 pièces codées historiques de P1E de 30 poses. Le chiffrage exclut les mesures et la sécurité aval encore à définir. Aucun accord de fabrication.

## Démarrage et fautes

[Résultats de démarrage](demarrage.csv). Chaque nombre représente des réussites sur huit coins par colonne, sans verdict global. Le témoin impose l’entrée horloge haute pour révéler une autorisation indue. Les temps de stabilité IO, AVDD et DVDD à 1, 2 et 4 ms sont hypothétiques. La commande de cœur monte à 3 ms. Le premier ordre arrive à 10 ms, le second à 11,4 ms pour la variante double et la libération GPIO12 à 11,5 ms. Le retour de EN à 36 ms suit son extinction à 34 ms.

| Test | Injection | Observation |
|---|---|---|
| 0 | Séquence nominale | Les trois logiques satisfont les quatre fenêtres |
| 1 et 3 | GPIO12 flottant ou libéré à 10,2 ms | Seule la double bascule tient RESETB bas jusqu’à 11 ms dans 8/8 cas par test |
| 2 | GPIO38 monté avant EN | Les deux variantes à fronts restent inhibées, la NAND autorise l’horloge trop tôt |
| 4 | GPIO38 reste haut au retour de EN | Reprise avec NAND dans 8/8 cas, aucune avec les variantes à fronts |
| 5 et 8 | Ordre absent ou deuxième front manquant | Absence de capture autorisée. Au test 8, RUN peut rester haut avec RESETB bas |
| 6 et 7 | GPIO13 bloqué bas ou relâché | L’isolement empêche le niveau bas prématuré. Si la sortie reste ouverte, le système ne quitte pas PWDN mais peut libérer RESETB |
| 9 | Deux impulsions à 100 µs d’intervalle et GPIO12 flottant | Échec de tenue dans 8/8 cas. Prévoir protection contre les impulsions parasites |

La colonne actif exige simultanément PWDN bas, RESETB et sortie de porte hauts. Elle ne prouve ni l’horloge à 24 MHz ni le trafic SCCB. Les essais ponctuels ne remplacent pas le chronogramme complet de la [figure 2-6 OV3660](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf).

## Coupure et retours

[Arrêts simples](arret.csv) · [Résistance de grille](serie.csv) · [Perte du 2,8 V](rearmement.csv)

Les défauts 0 et 1 retirent EN seul, 2 et 3 retirent aussi GPIO38, 4 et 5 retirent uniquement GPIO38 pour la NAND. Les cas pairs imposent un zéro, les impairs passent en haute impédance. Pour 4 et 5 la comparaison temporelle représente un budget hypothétique, le cœur reste alimenté. Sur les essais double, EN retombe après deux impulsions. Vérifier les derniers franchissements de RESETB, PWDN et horloge par rapport aux délais H59 de 805,55 et 1 255,25 ns. Ce sont deux simulations indépendantes. Les commandes et charges ne sont pas strictement identiques.

Dans les deux séries de 16 cas par valeur, la résistance de grille de 1 kΩ maintient une marge calculée de 212 ns minimum. Le minimum de GPIO13 passe de −442 mV à −65 mV au pire des deux séries. 470 Ω limite à −109 mV et 2,2 kΩ à −33 mV, avec respectivement 220 et 188 ns environ de marge. Le choix de 1 kΩ réutilise C11702. Le premier essai exploratoire de grille avait été lancé avant stabilisation de RESETB. La version conservée attend le régime établi et vérifie les niveaux avant chaque coupure.

La perte isolée de DOVDD de 5 à 15 µs puis son retour de 30 à 40 µs provoquent une reprise des sorties dans 16 cas sur 16 lorsque EN demeure haut. Si EN est abaissé à 4 µs puis rétabli à 42 µs, les 16 essais restent inhibés. Cette alerte est imposée avant le défaut et reste à réaliser. Le pic calculé vers la source idéale atteint 97 µA environ pendant la descente. Le modèle ne couvre ni les diodes de toutes les interfaces ni les limites de réinjection AXP. L’état de la porte hors plage est artificiel.

## Faisabilité de la surveillance aval

[Fenêtre d’alerte](fenetre.csv). Reprise du calcul H48 à 70 °C, V33 de 3,094 V, perte de régulation de 300 mV, tolérance de 3 %, courant de 12,8 mA. Pour une erreur relative e, une pente s et un délai total t, il faut un seuil nominal supérieur à (2,7 V + s × t)/(1 − e) et inférieur au minimum chargé divisé par (1 + e). Même à pente nulle, 2,710 V sous charge ne permettent pas une erreur de ±0,5 %. Hystérésis et bruit réduiraient encore la fenêtre. Un calcul exploratoire à 2,9 V donne un maximum à vide de 2,987 V, à seulement 13 mV de la limite. Conserver 2,8 V. Étudier une régulation plus précise et une détection de chute en amont. Une alerte aval seule ne garantit pas la chronologie en court-circuit.

## Reproduction et portée

Exécuter python3 variante.py puis python3 double.py pour produire les variantes. Lancer les huit fichiers .cir avec leurs .inc dans le même répertoire sous LTspice 26.2.1. Les journaux suffisent pour python3 -B controle.py, python3 budget.py et python3 seuil.py. Les 528 exécutions archivées comprennent 64 initiales, 96 pertes, 64 démarrages à un front, 64 chutes, 80 démarrages doubles, deux séries de 64 essais de grille et 32 retours de tension.

Modèles comportementaux avec bascules DFLOP, portes idéalisées, résistances de pilote et MOS niveau 1. Les données constructeur guident les hypothèses, sans modèle fabricant validé de cette chaîne. Le seuil MOS de 0,45 à 0,95 V reprend la dispersion à 25 °C. Les capacités sont constantes. Les huit coins combinent 2,716 ou 2,884 V, 10 ou 100 kΩ internes et deux groupes de charges et de seuils corrélés. Les pilotes de GPIO de 35/135 Ω dans grille et 20/65 Ω dans broche encadrent une sensibilité. Les limites de travail de 20 et 80 % du rail et les seuils Schmitt génériques sont à remplacer par des garanties de lot. Les essais ne couvrent pas les états indéterminés de la logique à la mise sous tension.
