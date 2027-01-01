# H184 · Vérification indépendante des creux IO à 20 MHz

Le [calcul RC](rc.py) relit la netlist [FrontFin](../174-horloge/FrontFin.cir) après vérification de son empreinte. Il reprend les éléments du banc H174, y compris les sources contrôlées représentant les plans, les rappels, les deux drains, les neuf capacités et les résistances série. La résolution est indépendante de LTspice. Les hypothèses physiques sont communes.

## Comparaison des minima au module sur 35 µs

| Carte | Pas en ns | Capacités de découplage | Tension minimale en V | Écart à 2,705 V en µV |
|---|---:|---:|---:|---:|
| [H164 avec LTspice H174](../174-horloge/FrontFin.txt) | 0,125 maximum | 100 % | 2,7048430 | −157,0 |
| [H164 par intégration RC](RC-174-0.125-1.0.csv) | 0,125 | 100 % | 2,7048429 | −157,1 |
| [H179](RC-179-0.125-1.0.csv) | 0,125 | 100 % | 2,7049312 | −68,8 |
| [H182](RC-182-0.125-1.0.csv) | 0,125 | 100 % | 2,7052167 | +216,7 |
| [H182](RC-182-0.0625-1.0.csv) | 0,0625 | 100 % | 2,7052167 | +216,7 |
| [H182](RC-182-0.0625-0.5.csv) | 0,0625 | 50 % | 2,7051180 | +118,0 |

Sur les onze valeurs H174, l’écart maximal au journal LTspice est de 0,197 µV. Pour les autres cartes, seule la résistance série AL1 varie à excitation égale. La réduction des capacités ne concerne ni les deux charges de bus de 47 pF, ni les résistances série. Le calcul H179 reste distinct du banc LTspice lancé sur cette variante.

## Méthode et limites

Dans chaque état des drains, le solveur réduit le système nodal aux ports des capacités. Il diagonalise la matrice des constantes de temps et intègre chaque mode pour une excitation linéaire par morceaux. Les tensions internes des capacités restent continues aux commutations. Les sorties sont échantillonnées sur la grille. Les points simultanés aux commutations utilisent l’état suivant. Le code est spécifique à ce banc dont les impulsions, les niveaux et les instants sont repris explicitement.

Une seule phase et une charge externe de 15 pF sur XCLK. Les capacités et le comportement des alimentations restent hypothétiques. La corrélation numérique ne valide pas les fronts réels ni les tolérances usine. Voir [AMDEC](AMDEC.csv). Rejouer sous jetable.py à priorité basse avec `bash suite.sh` dans ce dossier. [Journal CPU](ChargeCPU.csv).
