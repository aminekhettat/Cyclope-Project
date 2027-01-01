# H195 · Quel délai reste-t-il pour protéger le cœur ?

**Un superviseur qui signale seulement une anomalie au logiciel n’empêche pas les pics rapides du modèle.** Même avec une détection idéale à 1,550 V au niveau de C156, la marge minimale simulée n’est que de 42,74 ns pour interrompre le transfert avant dépassement de 1,575 V. Ce résultat conditionnel ne fixe pas une exigence constructeur. Il impose de distinguer la protection électrique, la mémorisation du défaut et le diagnostic.

## Étude limite sans modification de carte

Le [calcul](delai.py) réutilise la matrice fine de [H194](../194-reservoir/README.md). Il compare une ouverture théorique parfaite entre C156 et C18 avec le maintien du transfert. Cette fonction n’est pas implantée. Elle n’ajoute ni résistance, ni fuite, ni temps d’ouverture propre. L’alimentation amont est retirée dès le défaut, la consommation aval est nulle. Le cœur commence à 1,50 ou 1,53 V. Après ouverture, C18 et la capacité du module continuent à partager leur charge. Le critère retient le premier dépassement de 1,575 V au module ou sur leur moyenne pondérée par les capacités. Les 108 combinaisons par point de mesure et par seuil produisent [972 lignes](Delais.csv).

| Mesure à 1,550 V | Temps disponible minimal | Cas compatibles à 50 ns | à 100 ns | à 1 µs |
|---|---:|---:|---:|---:|
| C156 | 42,74 ns | 102 | 96 | 49 |
| C18 | 24,14 ns | 96 | 95 | 49 |
| Module | 21,99 ns | 95 | 84 | 48 |

Dans le cas H194 à 2,89 V en entrée, 1,5 V initial, 1 µF de chaque côté en plus des 1,1 µF de carte et défaut de 10 Ω, le seuil est détecté sur C156 à 676 ns. L’ouverture doit précéder 1 364 ns pour respecter le critère. Il reste environ 688 ns. Une mesure à 1,540 V sur C156 réduit les délais de détection mais laisse seulement 10 mV au-dessus de l’hypothèse haute à 1,530 V, avant tolérances, bruit et ondulation.

L’étude ignore les inductances et les protections du module. Elle ne modélise pas un composant réel et ne qualifie pas les temps nanosecondes. La limite absolue et les conditions du capteur restent celles discutées en [H193](../193-transfert/README.md). Une excursion hors plage de fonctionnement ne suffit pas à conclure à un dommage.

## Budget de chute en service

Le [calcul statique](marge.py) part des [144 points H182](../182-couloir/Marges.csv), avec les masses supposées séparées. Il ajoute séparément le trajet de 80 mA par J2.15 et le retour commun par J2.10, y compris SDA pendant l’acquittement. La garde basse du cœur est 1,430 V. La [résistance supplémentaire maximale à chaud](Resistance.csv) vaut au pire 274, 256 ou 205 mΩ pour des boucles symétriques respectives de 26, 40 et 80 mΩ à 25 °C. Cette réserve concerne DVDD seule. Les autres rails, la charge de pointe, le démarrage et le vieillissement peuvent l’invalider. Ne pas en déduire une autorisation de modifier la carte.

## Décision de revue

Ne pas créditer une coupure commune en amont de C155, une simple alerte ou une action sur EN_CORE comme couverture complète du défaut IN–OUT. Obtenir du fournisseur les charges, les valeurs installées, les protections et l’enveloppe tension-durée admissible. Une exigence de maintien intégral dans la plage normale sous ce défaut et une exigence de prévention de dommage n’imposent pas le même circuit. Arbitrer le critère avant tout choix d’architecture. [AMDEC](AMDEC.csv).

Depuis ce répertoire sous jetable.py à priorité basse, utiliser `bash suite.sh`. [Journal CPU](ChargeCPU.csv).
