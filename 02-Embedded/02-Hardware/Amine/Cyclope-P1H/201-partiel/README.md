# H201 · Renfort partiel de l’alimentation du cœur

**Copie d’étude uniquement.** Le [projet KiCad](Partiel/Cyclope.kicad_pro) repart de [H179](../179-diagonale/README.md). [H198](../198-coeur/README.md) reste le témoin à six renforts. On cherche ici à réduire la chute en fonctionnement sans reproduire les deux franchissements supplémentaires de 1,575 V lors d’un défaut interne de U153.

## Géométrie et contrôles

Le [seul renfort](Segments.csv) passe de 130 à 280 µm sur In2, entre X = 83,7 et 88,3 mm à Y = 68 mm. Les [surfaces](Surfaces.csv) donnent 0,7164 mm² de cuivre supplémentaire, soit environ 0,116 mg à 18 µm. Les 166 implantations et les 318 vias restent à leur place. Le [contrôle](comparer.py) vérifie les géométries de puissance après remplissage.

[ERC](erc.json), parité et connexions restantes à zéro. Le [DRC de référence](reference.json) conserve 45 écarts de jeu, 39 de largeur et 22 de retrait du bord. Les profils [expérimental](experimental.json), [0,1016](1016.json), [0,11](110.json) et [0,11 avec retrait 0,30](030.json) donnent zéro. Ces profils ne remplacent pas la référence.

## Distribution

Au [pas de 40 µm](DVDD-0.04.csv), l’aller de U153.5 à J2.15 passe de 157,066 à 138,291 mΩ à 20 °C. L’intégralité du gain vient de la couche interne. À 70 °C et 80 mA le gain attendu sur cet aller vaut 1,80 mV. La mesure différentielle sur module doit aussi inclure la nappe et le retour commun.

Reproduction sous jetable.py à priorité basse dans ce dossier avec `bash suite.sh`, puis `bash plans.sh`, `bash transfert.sh` et `python3 cpu.py seuils python3 seuils.py`. [AMDEC](AMDEC.csv) ouverte.

## Résultats et décision

Au [pas de 20 µm](DVDD-0.02.csv), 138,356 mΩ contre 157,122 mΩ pour H179. Les [72 coefficients du plan V33](Plan.csv) sont identiques aux deux maillages à la résolution de l’export. Le [contrôle](controle.py) place les ajouts à au moins 3,97 mm du bord et 4,91 mm de la zone interdite de l’antenne. Les trois [recouvrements ajoutés](Voisinage.csv) se projettent uniquement sur AVDD. La diaphonie reste à mesurer. La masse maximale estimée atteint 55,561 g et dépasse toujours 50 g. Voir les [27 trajets](Trajets.csv) et les [tensions en service](ModuleDC.csv) avec retour commun.

Sur les [324 cas de défaut](Defaut.csv), la classification reste identique à H179. Pour le départ à 1,5 V avec charge nominale de 80 mA, 18 cas sur 54 dépassent 1,575 V. Le franchissement peut toutefois avancer de 125 ns. Le pic peut augmenter de 2,11 mV sur la grille complète.

**Conserver H201 comme témoin.** La [recherche de seuils](seuils.py) fait varier la tension initiale de C155 entre 2,60 et 3,11 V au départ à 1,50 V. Les [seuils](Seuils.csv) sont bornés aux extrémités de cette plage si aucun franchissement ne s’y produit ou si le pic est déjà excessif au départ de la plage. La plus forte baisse de seuil atteint 11,36 mV contre un écart maximal de 0,044 mV entre les deux maillages. Le [journal CPU](ChargeCPU.csv) conserve l’arrêt du premier essai sur une inversion numérique de 4,45 × 10⁻¹⁶ V au plus. Une tolérance de 10⁻¹² V sur le contrôle de croissance suffit. Le critère électrique reste inchangé.

Les [quatre contre-exemples](Intervalles.csv) démontrent que la grille seule ne suffit pas. Pour 0,47 µF en entrée, 4,7 µF au module et 1 Ω de défaut, le seuil de C155 passe de 2,90983 à 2,89848 V. À 2,90416 V, le pic passe de 1,57461 à 1,57539 V. Ces écarts calculés peuvent être inférieurs aux incertitudes physiques. La résistance du cuivre ne remplace aucune protection.
