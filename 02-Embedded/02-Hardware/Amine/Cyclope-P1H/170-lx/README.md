# H170 · Liaisons du TPS63802 à la bobine

**H164 reste la référence.** [Bobine](Bobine) est une copie de comparaison. À 70 °C, la résistance cumulée des deux pistes descend de 3,385 à 2,672 mΩ. La baisse de 21,1 % rapporte 0,39 mW pendant la capture avec émission. Le gain ne justifie pas à lui seul d’augmenter la surface commutée sans qualification des parasites. La chute des alimentations caméra reste à traiter séparément.

## Géométrie

Selon les [recommandations de routage TI, §12.1](https://www.ti.com/lit/ds/symlink/tps63802.pdf#page=28), conserver les trajets de puissance courts et larges et éloigner la contre-réaction. Le [criblage](Distances.csv) montre que passer à 0,46 mm partout rapproche LX1 de VSYS à 0,070 mm. Même le décalage modéré réduit le jeu près de RESETB. Sur la copie, seuls les derniers millimètres côté L1 changent de largeur, sur 1 mm par liaison, de 0,24 à 0,40 mm et 0,38 mm. Les axes et les longueurs restent identiques.

Le [contrôle après remplissage](Controle.csv) retrouve 0,239 mm au minimum vers RESETB, 0,209 vers ARM_N et 0,900 vers FB. Les écarts sont calculés sur polygones approchés, la variation de 0,000003 mm vers V33 est sous la résolution du modèle. La projection des deux liaisons est intégralement couverte par GND sur In1. Les autres réseaux de puissance analysés sont inchangés. Le cuivre supplémentaire de 0,112 mm² représente 0,035 mg à 35 µm. [Masse haute](Masse.csv) de 55,561 g contre 50 g autorisés. Avec 0,13 mm de diélectrique et εr supposé de 4, la seule contribution plane supplémentaire vaut environ 0,030 pF. Cette approximation exclut les franges et le couplage aux signaux voisins.

## Comparaison à excitation commune

| Profil H155 | Courant efficace sur 100 µs | Crête du scénario | Pertes H164 → H170 | Chute de crête H164 → H170 |
|---|---:|---:|---:|---:|
| [Capture TX](Capture_TX.txt) | 0,739 A | 1,269 A | 1,846 → 1,457 mW | 4,295 → 3,390 mV |
| [Stress H07](H07.txt) | 1,294 A | 2,021 A | 5,671 → 4,476 mW | 6,842 → 5,400 mV |

Courants de bobine issus du [banc TI historique](../156-distribution/Conversion.csv). Les deux nouveaux bancs LTspice imposent le courant efficace constant pendant 100 µs puis la crête séparément pendant 1 µs pour contrôler la chute résistive. La durée de crête est arbitraire. Les résistances intègrent déjà la correction à 70 °C. Ces bancs isolent le cuivre, sans rejouer le convertisseur ni ajouter une seconde fois les résistances historiques. Ils ne valident ni la stabilité, ni les formes d’onde, ni la marge batterie. [Comparaison](Comparatif.csv) à 0, 20 et 70 °C et sensibilité à 28 µm, sans garantie du fabricant sur ce dernier chiffre.

## Sensibilité thermique

Le [calcul](chaleur.py) résout la conduction électrique sur la couche externe seule, les deux réseaux étant sans via ni autre couche. Pastilles équipotentielles, résistivité à 20 °C de 17,24 nΩ m, coefficient de 0,00393/K. La puissance de chaque triangle est partagée entre ses trois sommets. Pour le cuivre, hypothèses de 400 W/(m K), 385 J/(kg K) et 8 960 kg/m³ d’après le [tableau des propriétés de l’université de l’Illinois](https://ccc.illinois.edu/PDF%20Files/Reports12/ZHOU-X%20Steady-state%20HTC%20Spray%20Cooling%20Measurement%20-%20AMM%20Jul12.pdf#page=20).

Deux conditions distinctes à 70 °C donnent les résultats suivants sur la piste la plus chaude sous H07.

- Pastilles maintenues isothermes en régime permanent, hausse locale de 0,074 à 0,047 K. Vérification analytique par (RI)²/(8 k ρ), R et ρ à la température considérée.
- Cuivre initialement uniforme et isolé pendant une impulsion unique de 100 µs, hausse locale de 0,0162 à 0,0128 K. Euler implicite et contrôle de conservation de l’énergie. À 28 µm, multiplier ces hausses par 1,5625 à largeur constante.

Le passage de 10 à 7,5 µm de maille et de 10 à 20 pas de temps change R de moins de 0,51 % et les deux hausses de moins de 1 %. Les polygones LX de H155 et H164 sont identiques. Sur LX1, deux maillages fins indépendants donnent 27 344 et 27 339 nœuds, soit 1,405042 et 1,405009 mΩ. Le contrôle accepte 0,01 % entre maillages indépendants. Les [abaques de H167](../167-bilan/Thermique.csv) gardent leur alerte car le minimum reste 0,24 mm. Les deux modèles locaux ignorent les pertes alternatives, les soudures, l’accumulation des impulsions et les sources de chaleur U3 et L1. Ils ne prédisent aucune température de peau ou de cellule.

## Vérification et reprise

Quatre couches, 1 mm, contour, 166 implantations et 318 vias inchangés depuis H164. [Référence](reference.json) inchangée à 106 écarts dont 45 jeux, 39 largeurs et 22 retraits. Zéro connexion restante, divergence de parité ou erreur ERC. Les profils expérimental, 0,1016, 0,11 et 0,11 avec retrait 0,30 mm passent. [AMDEC ouverte](AMDEC.csv). Avant adoption, comparer les oscillations de LX, les perturbations de FB, RESETB et ARM_N, le rendement et la température en boîtier fermé.

Depuis ce dossier, sous jetable.py à priorité basse et avec les dépendances H156, lancer successivement `python3 cpu.py pistes python3 etude.py`, `bash suite.sh`, `bash thermique.sh`, `python3 cpu.py comparaison python3 comparer.py`, `python3 ../164-diodes/lancer.py Capture_TX H07` et `python3 cpu.py verification python3 audit.py`. Le lanceur réutilise les traces signées par empreinte du circuit. Pour un nouveau calcul, utiliser une copie sans les deux fichiers txt. [Journal CPU](ChargeCPU.csv) avec essais de mise au point inclus.
