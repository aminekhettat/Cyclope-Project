# H282 · Que traverse réellement le via de départ du 3,3 V ?

**Ne retirer aucun des 28 vias V33 sans reroutage.** Le [test de continuité](Coupures.csv) sur H227 montre que chacun dessert au moins un contact qui perdrait sa liaison cuivre à U3.6. Une perte de métallisation à X 115,15 et Y 80,90 mm en isolerait 38 sur les 41, dont U4.2, R9.1, D481.2, U81.4 et U301.14. Seuls U3.6, C8.1 et C9.1 resteraient réunis. L’ouverture du via à X 109,95 et Y 77,10 mm isolerait R9.1 seule. Il faut vérifier séparément la réaction de la régulation aux deux ouvertures. Aucune tension en défaut n’est déduite de ce test.

## Contrôle géométrique

[Lecture KiCad](coupures.py) sur copie de H227, zones remplies. Chaque trou relie les îlots conducteurs qu’il traverse. L’essai retire tour à tour ce lien vertical dans un graphe en conservant les anneaux sur chaque face. Il n’enlève aucune piste et ne modifie aucun fichier CAO. Les indices du graphe sont locaux au fichier. Se fier aux coordonnées. La liste porte sur les contacts V33 physiques. Les chemins éventuels à travers les composants ne font pas partie du cuivre.

Les [contacts](J-V33-0.11-Contacts.csv) et les [courants unitaires](J-V33-0.11-Tubes.csv) confirment la séparation. Entre les deux couches internes du via commun, les coefficients de C8 et C9 sont nuls à la précision numérique. Ceux de C10, C11, de U4 et des charges aval valent un. L’estimation de [H281](../281-cuivre/README.md) concentrait tous les condensateurs de sortie au niveau de U3. Elle omettait les recharges de C10 et C11 dans ce via.

## Rejeu des courants

La [trace de 24 171 points](Trace.csv) est extraite de RetourH227 entre 550 et 610 µs. Les 11 condensateurs du banc ont chacun une ESR de 20 mΩ. Leur courant moyen est déduit de la variation de charge interne sur chaque intervalle. Les courants imposés sont intégrés linéairement entre points successifs. Le [contrôle de conservation](Controle-J-fin.csv) reconstitue la liaison radio avec une différence maximale de 0,215 mA sur les moyennes par intervalle.

On projette les courants de la simulation réduite aux emplacements réels. Cette projection ne tient pas encore compte de la modification de ces courants par les impédances locales. [H283](../283-boucles/README.md) étudie cette sensibilité. Les valeurs ci-dessous ne dimensionnent pas seules le via.

| Intervalle de moyenne | Plus fort courant moyen du via | Courant efficace des moyennes | Somme C10 et C11 à la pointe | Liaison radio à la pointe |
|---|---:|---:|---:|---:|
| 25 ns | 847,68 mA | 555,01 mA | 381,71 mA | 345,96 mA |
| 100 ns | 835,92 mA | 544,76 mA | 358,08 mA | 357,84 mA |
| 500 ns | 579,71 mA | 490,56 mA | 95,11 mA | 364,60 mA |

[Courants des vias](Trous-J-fin.csv) sur 600 à 610 µs avec les 120 mA auxiliaires imposés sur le trajet du cœur. Le maximum à 25 ns débute à 608,825 µs. Le retour GND à X 112,25 et Y 68,45 mm atteint alors sur l’ensemble de la fenêtre 592,08 mA en valeur absolue de crête et 484,25 mA efficaces. Ses extrema ne sont pas simultanés avec ceux de V33. En plaçant la charge auxiliaire à U3, le départ V33 reste à 727,68 mA de maximum sur 25 ns. Les affectations des 120 mA sont des sensibilités électriques. Elles n’autorisent pas ce courant sur un circuit particulier.

À 25 ns, la [chute résistive de boucle en J](Bilan-J-fin.csv) atteint 66,54 mV contre [42,55 mV en P](Bilan-P-fin.csv) à courant imposé identique. Les pertes moyennes de V33 et de GND sur la fenêtre valent respectivement 26,10 et 6,47 mW en J, 15,07 et 6,00 mW en P. L’étage interne du via dissipe 0,916 mW en J. Les valeurs efficaces des moyennes minorent la valeur efficace continue si le courant évolue dans l’intervalle. La température en boîtier et la durée de répétition restent à établir.

## Validation et limites

Les [huit extractions](ports.py) croisent deux maillages et les cuivres de sensibilité J et P de H232 avec 14 ports V33 et 25 ports GND. L’ajout de surfaces équipotentielles aux pastilles des condensateurs modifie la matrice. La première assertion d’identité stricte a décelé cet effet. Sur la maille fine, seule la résistance propre du trajet vers D481 varie de plus de 0,001 mΩ sur V33, avec [0,681 mΩ de réduction](J-V33-0.11-Comparaison.csv) à 20 °C. Le [calcul](partage.py) contrôle la décroissance de l’énergie pour toute combinaison des anciens ports par les valeurs propres de la différence et la conservation des pertes des tubes par deux calculs. La [maille plus large](Bilan-J-large.csv) donne 66,24 mV au lieu de 66,54 mV. Cette convergence ne garantit pas les épaisseurs de fabrication. En cas d’égalité entre deux étages, l’ordre des arrondis peut changer l’étage indiqué par le maximum. Comparer les lignes de type `depart` pour l’étage interne.

Reproduire sous environnement jetable à basse priorité. Le fichier CSV de trace compressé reste sous `~/.cache/cyclope-validation/H282`. Le premier export sans VIN a été complété avant les calculs pour isoler le courant des condensateurs amont.

```bash
bash suite.sh
python3 lecture.py coupures python3 coupures.py
python3 lecture.py entree python3 trace.py CHEMIN/RetourH227.raw
python3 lecture.py partage python3 partage.py J-fin J-large P-fin P-large
```

[Journal CPU](ChargeCPU.csv), [lecture](ChargeLecture.csv) et [AMDEC](AMDEC.csv).
