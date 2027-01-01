# H166 · Retour possible des ponts ADC vers V33

Le cas étudié est une perte de V33 alors que l’AXP peut encore fournir une ou deux sorties de mesure. Le banc commence avec V33 vide pour isoler la contribution des ponts. Il ne prédit pas la chronologie d’un arrêt réel. L’état des ALDO pendant les resets, au démarrage sans firmware ou après un défaut demeure à confirmer auprès du fournisseur.

## Modèle de défaut

La [liste de connexions LTspice](Retour.cir) comprend 64 sous-circuits indépendants. Les [connexions](../154-chgled/connexions.csv) et les deux nomenclatures déterminent les résistances et la capacité nominale. Les 15 condensateurs reliés entre V33 et GND totalisent 77,1 µF. R9 et R10 représentent une charge de 329,9 kΩ si le courant FB est négligeable. Le [TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf) dispose d’une déconnexion de charge à l’arrêt. Cette propriété ne donne pas une garantie de décharge de toute la carte. Le banc omet les fuites propres au convertisseur et suppose sa sortie non alimentée.

Les scénarios croisent les deux rapports de pont, une ou deux voies en service, 25 ou 100 % de capacité effective, une charge résiduelle de 1, 10 ou 100 kΩ ou presque ouverte, et un seuil hypothétique de 0,2 ou 0,5 V. On applique 2,884 V pendant une seconde avec des transitions de 100 µs. Les deux voies actives sont supposées identiques. Une voie absente ne contribue pas au courant.

Le chemin de retour est fictif, unidirectionnel, de conductance 10 mS par voie au-dessus du seuil. Ce choix explore un mécanisme possible. Il n’établit ni la présence de cette structure dans le WROOM ni un courant admissible. Sans chemin interne conducteur, le courant de retour de ce modèle tombe à zéro et la tension du GPIO reste celle du diviseur. Aucune valeur de courant non nul ne vaut autorisation de fonctionnement hors alimentation. Les autres chemins par les bus et les entrées ne sont pas inclus.

## Résultats

| Indicateur maximal parmi les cas de chaque version | H164 | H165 |
|---|---:|---:|
| Courant théorique au départ à V33 nul et source haute | 493 µA | 173 µA |
| V33 simulé après 100 ms | 1,086 V | 0,475 V |
| V33 simulé après 1 s | 1,247 V | 0,621 V |
| V33 simulé 1 s après retrait de la source | 1,192 V | 0,581 V |

Le maximum de chaque colonne est pris séparément pour chaque ligne. Les cas 20 et 52 des [résultats](Resultats.csv) comparent la même charge de 10 kΩ, les deux ponts, 77,1 µF et 0,2 V de seuil. V33 après une seconde passe de 0,993 à 0,454 V. Les 32 paires vont dans le même sens. Avec une broche court-circuitée à zéro et ALDO limité à 2,884 V, la borne résistive par broche vaut 2,884 V divisé par la résistance haute minimale, soit 291,3 µA sur H164 et 115,9 µA sur H165. Ces bornes concernent uniquement les ponts alimentés en continu.

La [vérification indépendante](verifier.py) transforme chaque pont en équivalent de Thévenin. Pour la montée, le maximum théorique stationnaire est la tension de Thévenin diminuée du seuil puis multipliée par la part de résistance de charge dans le circuit série. La constante de temps vaut C multipliée par la mise en parallèle des résistances série et de charge. Deux échelons espacés de 100 µs encadrent la rampe. Après le retrait, seule la charge décharge V33. Comparaison aux trois instants avec 20 µV de tolérance numérique. Rejouer sous jetable.py à priorité basse avec `bash suite.sh`. Le [journal CPU](ChargeCPU.csv) accompagne le [journal de simulation](Retour.txt).

## Décision de séquence

H165 réduit le retour potentiel sans garantir l’isolation. Conserver la condition matérielle suivante pour la revue. AL1 et AL2 ne doivent pas polariser les ADC lorsque le domaine du WROOM est absent, y compris au reset ou en panne. L’ordre logiciel normal ne suffit pas à démontrer cette condition.

1. Obtenir le profil usine AXP2101 et la chronologie de sortie lors d’une insertion USB, d’une batterie faible et d’un arrêt forcé. Demander au fournisseur du module les limites sur les entrées hors alimentation.
2. Sur un futur banc autorisé, relever ensemble V33 sur TP5, CHIP_PU, AL1, AL2, GPIO2 et GPIO3 lors de la perte de régulation et au retour de l’USB. Mesurer aussi la décharge des trois voies caméra.
3. En l’absence de preuve, conserver l’[AMDEC ouverte](AMDEC.csv) et demander arbitrage avant ajout d’une isolation matérielle. Un superviseur placé en aval de la caméra ne coupe pas de lui-même les ponts situés en amont.

Aucun changement de schéma ni de cuivre en H166. Les contrôles KiCad restent ceux de [H164](../164-diodes/README.md) et de [H165](../165-adc/README.md).
