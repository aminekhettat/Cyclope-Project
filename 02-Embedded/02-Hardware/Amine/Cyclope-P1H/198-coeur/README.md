# H198 · Réduction de la chute sur DVDD

**Décision après essais de défaut. Ne pas adopter H198 en l’état.** Deux cas de transfert de charge supplémentaires dépassent la plage de fonctionnement du cœur. Le gain en service justifie de conserver ce témoin pour une future évaluation de la protection.

**Copie de vérification [Cœur](Coeur/Cyclope.kicad_pro), dérivée de [H179](../179-diagonale/README.md).** Cette copie conserve la diagonale AL1 de H179. Les sept élargissements AL1 de H182 ne sont pas inclus. Le choix de H179 permet de tester DVDD sans cumuler la réduction de V33 observée sur H182.

## Modification et effet électrique

Le [relevé des axes](DVDD.csv) indique les largeurs possibles en gardant les autres pistes et le plan V33 comme obstacles. Le [générateur](carte.py) augmente la largeur sur [six portions](Segments.csv). Quatre sur In2 passent de 0,13 mm à des valeurs de 0,24 à 0,58 mm. Deux au recto passent à 0,60 mm sur la branche du condensateur C18. Cette branche ne débite pas en continu dans le test U153.5 vers J2.15. Le gain continu provient de la couche interne.

| Pas du maillage | H179 en mΩ | H198 en mΩ |
|---|---:|---:|
| 40 µm | [157,066](../167-bilan/DVDD.csv) | [105,750](DVDD-0.04.csv) |
| 20 µm | [157,122](../194-reservoir/DVDD-0.02.csv) | [105,838](DVDD-0.02.csv) |

La résistance à 20 °C baisse de 32,7 % à maille comparable. À 80 mA et cuivre à 70 °C, la chute de tension de cet aller diminue de 4,91 mV. Le retour commun n’est pas inclus dans ce chiffre. La [grille de service](ModuleDC.csv) le réintègre en séparant le courant du cœur de celui des IO et de SDA. Elle reprend la charge de H174 avec les résistances au pas de 40 µm. Les effets de la nappe sont séparés de la chute de la carte. Les [27 trajets](Trajets.csv) reprennent la convention H187 pour la comparaison avec H155 et H179.

## Contrôles de fabrication

[ERC](erc.json), parité et connexions restantes à zéro. Le [DRC de référence](reference.json) donne 106 écarts, dont 45 jeux, 39 largeurs et 22 retraits. Les contrôles [expérimental](experimental.json), [0,1016](1016.json), [0,11](110.json) et [0,11 avec retrait 0,30](030.json) donnent zéro. Aucun changement de règle. Les 166 implantations et les 318 vias sont conservés. [Comparaison](comparer.py) et [surfaces](Surfaces.csv).

Le premier contrôle a détecté une différence de remplissage V33 de 0,00000011945 mm², localisée entre (77,57661 et 77,60050) mm en X et (68,54614 et 68,63529) mm en Y. La différence est conservée dans le rapport. Le contrôle complémentaire exige à la fois un écart de surface inférieur à 0,000001 mm² et une distance de Hausdorff inférieure à 0,00001 mm pour V33. Ces seuils d’analyse numérique ne modifient aucun seuil KiCad.

Les [deux extractions de chaque carte](Plan.csv) comparent les 36 coefficients de transfert V33 aux pas de 0,16 et 0,11 mm. L’écart maximal est de 0,00044 µΩ au premier pas et de 0,00026 µΩ au second. La résistance U3.6 vers U4.2 vaut 50,35448749 mΩ au pas fin sur les deux cartes. La différence de remplissage ne produit donc aucune pénalité résolue sur ce trajet. Cette comparaison porte sur la conduction continue.

## Reproduction

Depuis ce dossier, sous jetable.py à priorité basse, lancer successivement `python3 cpu.py diagnostic python3 espace.py`, `bash suite.sh`, `bash plans.sh` puis `bash transfert.sh`. Le dernier lot vérifie le contour, le voisinage et la conservation des données du projet, réextrait DVDD et réutilise les matrices VIN_D et GND de H194. Le [journal](ChargeCPU.csv) conserve les erreurs intermédiaires de comparaison du remplissage et de calcul du bord. Le second contrôle reconstruit un polygone avant de mesurer sa frontière. Les rapports ERC et DRC n’ont pas été modifiés.

## Marges en service et en défaut

À 40 mΩ de boucle symétrique, le minimum calculé en service sur 144 points atteint 1,45538 V au module, soit 25,38 mV au-dessus de la garde de 1,430 V. La résistance ajoutée admissible dans ces conditions au seul regard du cœur vaut 317 mΩ à chaud. Ce budget ne donne pas une garantie pour les pointes ou la tension haute. La chute de crête sur l’aller du cuivre au profil H155 passe de 19,41 à 12,65 mV. La perte efficace calculée passe de 0,249 à 0,163 mW. La masse de cuivre ajoutée face à H164, diagonale H179 incluse, est de 0,779 mg. Le cas haut reste à 55,561 g.

Le [contrôle géométrique](controle.py) place les ajouts à au moins 3,748 mm du contour et à 4,85 mm de la zone interdite de l’antenne. Aucune autre piste de réseau différent n’est déplacée. Les [14 recouvrements supplémentaires](Voisinage.csv) au dos concernent AVDD, A_D2, DOVDD, PWDN, RESETB et SIO_C. Les plans restent les mêmes à la précision chiffrée ci-dessus. L’effet capacitif de ces recouvrements demande un empilage confirmé et un contrôle de diaphonie.

Le [calcul de défaut](Module.csv) reprend les 324 points de [H194](../194-reservoir/README.md) avec les matrices DVDD [fine](Ports-DVDD-0.02.csv) et [grossière](Ports-DVDD-0.04.csv). Les colonnes Pic179 du [comparatif](Defaut.csv) reprennent H194, car H179 et H182 ont les mêmes cuivres DVDD, VIN_D et GND. La source amont disparaît instantanément. Le défaut résistif entre entrée et sortie est imposé. L’hypothèse ne décrit pas une panne constatée.

À 1,5 V initial et 80 mA nominaux, 20 cas sur 54 dépassent 1,575 V contre 18 auparavant. Les deux nouveaux cas à VIN_D initial de 2,89 V atteignent 1,57574 V et 1,57612 V. Ils correspondent respectivement à 0,47 µF en entrée, 4,7 µF au module et 1 Ω de défaut, puis 1 µF, 0,1 µF et 10 Ω. Sur la grille entière, le pic augmente au maximum de 5,78 mV. Le franchissement peut survenir 325 ns plus tôt. Les incertitudes physiques dépassent potentiellement les écarts observés. Ne pas compter sur la résistance de la piste comme protection.

[AMDEC](AMDEC.csv) ouverte. Aucune validation d’une protection, du fonctionnement en panne ou de l’aptitude à fabriquer.
