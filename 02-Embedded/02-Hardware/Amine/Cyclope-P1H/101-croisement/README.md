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

## Premier croisement terminé · Source basse, pont haut

[Journal LTspice](coin0H101.log) · [Enveloppes](coin0H101.csv) · [Comparaison](comparaison.csv)

À 3,32 V de source avec 520 mΩ et 12 µF, le pont 56,56 kΩ / 9,99 kΩ donne 3,14695 V au creux de la pointe et 3,51971 V à la retombée au WROOM. À VOH supposé de 95 %, la pire marge H99 est de −64,82 mV. Dans les 85 tranches après la pointe, 28 présentent au moins un instant de marge négative, contre sept au pont bas. Le maximum dépasse le plafond de calcul H85 de 3,465 V de 54,71 mV, sans franchir la borne de fonctionnement de 3,6 V du module.

Le simple décalage de consigne surestime le minimum en charge de 9,01 mV et sous-estime le maximum après décharge de 8,63 mV. H100 est donc utile pour trier les variantes, avec une erreur dynamique à prendre en compte. Le modèle conserve les avertissements numériques sur les diodes et ne couvre pas les limites de référence et de température. Le deuxième croisement reste à contrôler. Pour reproduire cette étape seule, passer uniquement 0 en dernier argument de controle.py.
