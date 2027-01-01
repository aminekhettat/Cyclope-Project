# H182 · Sept élargissements de la piste AL1 sur In2

**Garder [Couloir](Couloir/Cyclope.kicad_pro) en comparaison.** L’amélioration caméra est réelle dans le modèle, mais elle ne garantit pas la garde de 5 mV. La perte de cuivre sur V33 justifie de conserver [H164](../164-diodes/README.md) comme témoin. Aucun changement de composant, de fonction ni d’accès.

## Implantation et fabrication

Le [générateur](couloir.py) part de [H179](../179-diagonale/README.md) et sélectionne [sept portions](Segments.csv) de l’enveloppe protégée [H181](../181-in2/Protege-axes.csv). Il garde une largeur constante par renfort pour éviter une succession de microsegments. Le [contrôle](comparer.py) retrouve les 166 implantations et les 318 vias inchangés, contre 319 sur H155. Quatre couches, 1 mm. Les ajouts In2 restent à au moins 0,80 mm du bord haut et 0,85 mm de la zone interdite de l’antenne. Aucun changement du contour ou de la face des connecteurs.

[ERC](erc.json), connexions manquantes et parité à zéro. [DRC de référence](reference.json) identique à H164, 45 jeux, 39 largeurs et 22 retraits au bord, soit 106 écarts contre 108 sur H155. Zéro en [expérimental](experimental.json), à [0,1016](1016.json), [0,11](110.json) et [0,11 avec retrait 0,30 mm](030.json). Les règles de série restent à confirmer.

Le [remplissage](Surfaces.csv) ajoute 1,555 mm² sur AL1 et retire 0,661 mm² sur V33. La [projection](Projection.csv) montre une perte de couverture de 0,0171 mm² sous deux segments de masse au dos, dont 0,070 mm d’axe supplémentaire hors V33. Aucun axe de signal ne perd de couverture significative. La variation de surface sur PWROK vaut 1,52 × 10⁻⁸ mm². Le plan GND reste intact. Ces tests géométriques ne valident pas la CEM. Avec le delta H179, le gain de masse de cuivre est de 0,302 mg par rapport à H164. Le cas haut reste à 55,561 g, hors limite de 50 g.

## Résistance et tensions

| Mesure calculée | H155 | H164 | H179 | H182 |
|---|---:|---:|---:|---:|
| AL1 à 20 °C, pas 20 µm, mΩ | 161,003 | 128,612 | 125,209 | 114,214 |
| Cas H174 au-dessus de la garde à 40 mΩ, sur 144 | non rejoué | 66 | 79 | 115 |

[Pas 40 µm](AL1-0.04.csv) et [20 µm](AL1-0.02.csv) à moins de 0,1 %. L’économie sur In2 vaut 10,996 mW à 1 A de normalisation. Il manque 15,25 mΩ pour la [cible H180](../180-budget/README.md). Avec la boucle symétrique de 40 mΩ, les [144 calculs](Marges.csv) donnent 48 réussites au repos, 34 en écriture et 33 en acquittement. Pire garde −0,431 mV. Aucun cas à 80 mΩ. La limite la plus contraignante vaut 33,19 mΩ pour cette grille.

La résistance de U3.6 à U4.2 passe de 50,354 à 50,588 mΩ au [pas 110 µm](182-V33-0.11.csv). Le [pas 160 µm](182-V33-0.16.csv) donne 50,370 mΩ sur H182. L’écart entre cartes est comparable à celui du maillage. Le WROOM reste au-dessus de 3,0678 V sur cette grille, avec une perte modélisée de 0,049 à 0,123 mV. Ces résultats ne couvrent pas la batterie basse, les pointes radio hors modèle ni la tolérance de section. [AMDEC](AMDEC.csv) ouverte.

## Reproduction

Depuis ce dossier, sous jetable.py à priorité basse, lancer séparément `bash suite.sh`, `bash plans.sh` puis `python3 cpu.py bilan2 python3 rapport.py`. Le premier bilan appelait deux fois le pas fin pour V33. Le bilan corrigé sélectionne explicitement les deux matrices en conservant la même masse de référence. Le [journal](ChargeCPU.csv) inclut une suspension à 71,25 % et une reprise après cinq secondes à 40,44 %.
