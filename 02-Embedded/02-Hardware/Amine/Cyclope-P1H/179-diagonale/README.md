# H179 · Déplacement local de la diagonale AL1

**Copie d’étude.** [Diagonale](Diagonale/Cyclope.kicad_pro) part de [H164](../164-diodes/Renfort/Cyclope.kicad_pro). H178 est écartée. La branche de TP22 reste en place. L’essai porte sur la chute continue entre U1.18 et U151.1 et le comportement pendant un échange SCCB.

## Géométrie

Le départ de la diagonale côté source passe de (83,85 / 63,85) à (83,50 / 63,85) mm. Son extrémité rejoint (82,60 / 64,75) et se prolonge verticalement jusqu’au via existant. Les deux tronçons de 0,13 mm passent à 0,40 mm. La piste horizontale adjacente reste à 0,60 mm. Trois segments au recto changent. Le remplissage conserve GND, V33 et les autres alimentations selon le [contrôle des surfaces](Surfaces.csv).

Les 166 implantations et les 318 vias restent identiques. [ERC](erc.json), connexions manquantes et divergences de parité à zéro. Le [DRC de référence](reference.json) retrouve les mêmes 106 écarts sur les mêmes objets. Aucune violation dans les rapports [expérimental](experimental.json), [0,1016](1016.json), [0,11](110.json) et [0,11 avec retrait 0,30](030.json). La masse supplémentaire de cuivre estimée est de 0,158 mg. Le cas haut reste à 55,561 g.

## Extraction et calcul en charge

| Carte | AL1 à 20 °C au pas de 20 µm |
|---|---:|
| [H155](../160-sections/155-AL1.csv) | 161,003 mΩ |
| [H164](../161-bord/AL1-0.02.csv) | 128,612 mΩ |
| [H178](../178-al1/AL1-0.02.csv) | 129,751 mΩ |
| [H179](AL1-0.02.csv) | 125,209 mΩ |

Le [maillage à 40 µm](AL1-0.04.csv) donne 125,121 mΩ, écart inférieur à 0,08 %. À 1 A, la perte au recto passe de 10,886 à 7,484 mW. La contribution interne de 94,447 mW reste la plus élevée. À courant égal, le [gain continu](Marges.csv) à chaud est compris entre 0,072 et 0,096 mV pour les 144 points H174. À 40 mΩ de boucle, le nombre de points respectant la garde IO passe de 66 à 79. Aucun des 144 points ne passe à 80 mΩ.

## Vérification transitoire

Le [banc SCCB à charge d’horloge moyenne](Bus179.txt) reprend [H174](../174-horloge/README.md) et remplace uniquement la résistance série du trajet AL1. Le minimum remonte de 2,704987 à 2,705076 V. La garde de 76 µV est inférieure à la variation provoquée par les fronts.

Sous jetable.py à priorité basse, utiliser `bash suite.sh` pour reconstruire la copie et rejouer les contrôles KiCad et le calcul du cuivre. Utiliser `bash essais.sh` pour les charges continues, les deux bancs LTspice et la comparaison, puis `python3 cpu.py verification python3 verifier.py`. Les fichiers txt existants sont contrôlés par empreinte. Les sources du projet initial restent inchangées.

## Fin de la vérification

Le [journal LTspice 26.2.1](Front179.txt) est complet. Sur 35 µs, le minimum différentiel au module avec les fronts de l’horloge de 20 MHz passe de 2,704844 V à 2,704932 V. La [comparaison](Transitoires.csv) donne un gain de 88 µV sur ce minimum. La moyenne entre 30 et 35 µs atteint 2,705078 V. Sur l’acquittement long, la tension manque la garde de 2,705 V de 68 µV. Elle reste au-dessus de 2,700 V. Le minimum de [H184](../184-fronts/RC-179-0.125-1.0.csv) diffère de 0,74 µV. Les modèles partagent les mêmes hypothèses physiques.

La [vérification finale](verifier.py) confirme que seules six lignes de coordonnées et largeurs changent dans le PCB. La [projection locale](Geometrie.csv) du cuivre AL1 hors GND In1 passe de 0,1361 à 0,1868 mm² sans découpe supplémentaire du plan. La distance à la zone d’antenne reste de 0,60 mm localement. Le [bilan](Bilan.csv) compare la perte résistive pour deux sections et trois températures. Conserver H164 comme référence et H179 comme témoin améliorant la chute. Aucune validation de série. Voir les [retours partagés H204](../204-masses/README.md) et l’[AMDEC](AMDEC.csv).
