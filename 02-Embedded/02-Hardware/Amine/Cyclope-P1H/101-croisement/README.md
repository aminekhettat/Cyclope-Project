# H101 · Quand observer les onze voies vidéo ?

**Essai en cours.** H100 donne une approximation par décalage. Les deux bancs joints inversent le pont de H07 tout en conservant le modèle TI, la charge de 858 mA, la référence interne et le solveur à trapèzes. Le cas 0 associe désormais la source basse au pont haut et le cas 2 la source haute au pont bas. Les calculs sont séquentiels.

## Référence avant croisement

Le [relevé par phase](reference.csv) couvre les cinq profils du pont H07, dont deux pour la pointe de 400 mA de H94. Chaque tranche d’une microseconde utilise le maximum du WROOM et l’enveloppe basse du niveau haut de H99 à 95 % sur les 65 cas de nappe admissibles. Une tranche comptée signale un risque à un instant de la tranche. Sa durée réelle et le nombre de fronts touchés sont inconnus.

| Source et pointe | Avant, 40 tranches | Pendant, 105 tranches | Après, 85 tranches |
|---|---:|---:|---:|
|0 à 858 mA|0|0|7|
|1 à 858 mA|0|0|5|
|2 à 858 mA|5|0|0|
|0 à 400 mA|0|0|0|
|2 à 400 mA|5|0|0|

Les valeurs indiquent les tranches dont la marge haute devient négative. En ne mesurant que le palier, les cinq essais paraîtraient satisfaisants. Déclencher aussi sur les transitions de charge avec pré-déclenchement. Mesurer les masses au capteur et au récepteur et vérifier qu’un échantillonnage vidéo a réellement lieu. Un décalage logiciel ne protège pas des transitions imprévues.

## Reproduction

Exécuter controle.py sans argument pour la référence. Après les deux simulations sous LTspice 26.2.1, placer les journaux dans ce dossier. Lancer python3 controle.py DOSSIER_RAW 0 2 avec les RAW, les netlists et le modèle vérifié H07 dans le dossier indiqué. Comparer les extrema calculés au décalage théorique de ±61,6 mV. L’analyse refuse les traces incomplètes.
