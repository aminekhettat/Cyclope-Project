# H277 · Réarmement caméra, délai et incertitude des lectures

**Conserver les capacités de H227.** Étudier au banc une acquisition toutes les 167 à 175 µs avec livraison sous 50 µs et mémorisation continue des défauts fugitifs. Les 36 936 essais C++ sur les capacités H227/V1 confirment l’arrêt dans le délai. Sur V2, les 12 312 essais DOVDD expirent. Le résultat suppose une mesure aval indépendante, absente sur la carte actuelle. Les entrées amont de [H263](../263-adc/README.md) ne peuvent pas alimenter seules cette fonction.

## Pourquoi l’attente de quatre millisecondes ne suffit pas

Le [contrôle H172](../172-repos/repos.hpp) exige une mesure au plus égale à 95 mV avec 5 mV d’erreur, puis au moins 500 µs de lectures basses. La réception finale doit intervenir sous 4 000 µs par voie. La mesure doit donc devenir sûrement basse à 90 mV suffisamment tôt. Un retour observé ou une alerte interdit le réarmement.

Avec des dates entières en µs, un pas d’acquisition au plus égal à P et un retard de livraison au plus égal à D, réserver P−1 après le premier instant entier sûr, puis au plus 499+P pour confirmer, puis D. Cette borne suppose des lectures valides et une absence de remontée signalée. Pour P et D à 250, la décharge dispose de 2 752 µs. Les [quatre essais de frontière](Frontieres.csv) du contrôleur C++ confirment l’acceptation à 4 000 et le refus à 4 001. Ce modèle admet des lectures en file. Le pilote réel devra satisfaire aussi l’espacement des réceptions. Le cas idéal de 3 500 µs ne réserve que la durée de stabilité.

Avec 1 µF externe, R de décharge de 300 Ω, 2,884 V initiaux et 1,6 µF sur la carte, DOVDD atteint 90 mV en 2 704,4 µs. Il reste 47 µs entières et seulement 18,31 µA de retour constant admissible. À retour nul, la capacité externe limite vaut 1,046 µF. Ces limites ne se cumulent pas. [Synthèse](Synthese.csv) et [720 budgets](Budget.csv) d’après les [240 cas RC de H245](../245-cem/Sequence.csv). Une limite négative de courant signale un besoin de décharge supplémentaire.

## Risque de faux retour et cadence candidate

Le [contre-exemple](Bruit.csv) utilise la décroissance précédente et deux erreurs autorisées. À 2 630 µs, 99,002 mV donnent une lecture de 95 mV. Cinquante microsecondes après, 92,855 mV donnent 97 mV. Le contrôle détecte une remontée bien que le rail descende. Le refus reste sûr et peut indisponibiliser le produit.

En décharge exponentielle monotone, le temps entre 100 et 90 mV vaut RC × ln((100−F)/(90−F)), avec F le plancher en mV dû au courant entrant constant. Si F atteint 90 mV, aucune garantie de franchissement. Lorsque la traversée est plus courte que le pas minimal, deux lectures successives ne peuvent pas tomber dans cette bande. Après une première lecture basse, la prochaine est alors sûrement basse dans le modèle.

Pour des intervalles de 167 à 175 µs, trois intervalles couvrent 501 à 525 µs. La première lecture doit arriver au plus tard 175 µs après commande pour l’acquisition et 225 µs pour la réception. Réserver 174 + 525 + 50 µs après le premier instant entier sûr. Le budget atteint 3 251 µs. Ce choix exige une surveillance continue des alertes entre lectures. Conserver la détection de toute remontée et de tout échantillon périmé.

| Rail H227/V1 avec 1 µF externe par voie | Décharge supposée | Vers 90 mV à 100 µA | Traversée 100 à 90 mV | Dernière réception observée |
|---|---:|---:|---:|---:|
| DVDD | 240 Ω | 1 591,1 µs | 71,1 µs | 2 333 µs |
| AVDD | 300 Ω | 2 433,1 µs | 97,1 µs | 3 172 µs |
| DOVDD | 300 Ω | 3 012,5 µs | 120,2 µs | 3 749 µs |

À 100 µA sur DOVDD, la borne analytique est 3 762 µs, soit 238 µs disponibles pour les délais non intégrés, notamment l’activation de la décharge. Le plafond lié au temps est 153,52 µA, celui lié à la bande 160,38 µA. Sur V2, la seule décharge DOVDD à courant nul prend 3 640,5 µs. [Calcul détaillé](Cadence.csv).

## Vérification et limites

[73 872 essais](Etapes.csv) avec la classe Confirmation inchangée, pour chaque rail séparément, deux cartes électriques, 0 et 100 µA, neuf périodes entières fixes, toutes les phases initiales et quatre suites d’erreurs entières bornées à 5 mV. Les rails précédents sont supposés à zéro. Le dernier délai observé est renseigné uniquement en cas de succès. La borne analytique couvre les intervalles variables indiqués. L’essai utilise des codes de mesure simulés. Le code embarqué reste intact.

Vérifier sur un banc autorisé la capacité effective, la nappe, les fuites après coupure de chaque rail, la disparition de VIN, le reset simultané et les horodatages sous trafic. Les résistances sont des sensibilités [H171](../171-decharge/README.md). Les décharges actives peuvent disparaître en perte d’alimentation. La preuve exige la mesure des rails côté module, l’absence d’alerte et la qualification de la première trame après reprise. [AMDEC](AMDEC.csv) ouverte.

Sous environnement jetable à basse priorité, exécuter successivement les commandes suivantes.

```bash
bash suite.sh
bash bruit.sh
bash etapes.sh
python3 cpu.py cadence python3 cadence.py
```

[Journal](ChargeCPU.csv). Deux assertions initiales ont révélé un premier retard de 251 µs et une première lecture avant le passage sous 100 mV. Les stimuli ont été corrigés sans modification des critères de H172.
