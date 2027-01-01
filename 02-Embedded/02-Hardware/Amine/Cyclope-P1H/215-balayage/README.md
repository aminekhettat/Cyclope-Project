# H215 · Lire les trois rails l’un après l’autre

**Un échantillon toutes les 100 µs sur une voie partagée ne donne qu’une lecture toutes les 300 µs par rail.** Cela dépasse déjà la limite de fraîcheur de H214. Si les trois mesures sont publiées en fin de cycle, la plus ancienne peut atteindre 500 µs juste avant la publication suivante. Les temps de commutation, de stabilisation et de traitement ne sont pas inclus.

## Calcul et vérification

Le [calcul](lecture.py) reprend les fenêtres sous seuil de [H169](../169-armement/Fenetres.csv) avec un pas maximal LTspice de 0,25 µs. Les durées sont 17,791 µs pour IO, 55,135 µs pour AV et 121,689 µs pour le cœur. Le [recoupement](Recoupement.csv) retrouve les 15 décomptes de phases H169 avant de décaler les acquisitions successives IO, AV puis cœur. Les [132 cas](Balayage.csv) distinguent publication immédiate ou groupée et perte éventuelle du premier échantillon situé dans le creux. La colonne des manques concerne la détection directe du creux, indépendamment de l’alerte de péremption.

| Créneau par acquisition | Période par rail | Âge maximal en publication groupée sans perte | Phases entières manquant le creux IO sans perte |
|---|---:|---:|---:|
| 5 µs | 15 µs | 25 µs | 0/15 |
| 10 µs | 30 µs | 50 µs | 12/30 |
| 50 µs | 150 µs | 250 µs | 132/150 |
| 100 µs | 300 µs | 500 µs | 282/300 |

Le temps maximal entre deux conversions doit être comparé à la durée du creux. Pour couvrir le seul creux IO étudié, le créneau théorique doit être inférieur à 5,93 µs sans perte, ou 2,965 µs si une conversion est perdue. Avec un créneau de 3 µs et une perte, les neuf phases entières donnent toutes une détection. En phase continue, 2,32 % de la période restent pourtant sans détection. La fraction est la partie de période non couverte par la fenêtre après déduction des périodes perdues. Ce chiffre n’est pas une probabilité de panne.

## Conséquence pour l’architecture

Conserver la date la plus ancienne pour autoriser la vidéo et traiter tout défaut connu immédiatement. Un indicateur matériel mémorisé mérite d’être comparé au balayage si l’étude est autorisée. Ces chiffres supposent des lectures instantanées, des seuils idéaux et une cadence régulière. Ils ne valident aucune capacité ADC de l’ESP32, aucune solution de multiplexage et aucune durée de creux admissible du capteur. Les ADC amont existants ne fournissent pas ces trois mesures.

Sous jetable.py à priorité basse, utiliser `python3 cpu.py continu python3 lecture.py`. [Journal CPU](ChargeCPU.csv) et [AMDEC](AMDEC.csv).
