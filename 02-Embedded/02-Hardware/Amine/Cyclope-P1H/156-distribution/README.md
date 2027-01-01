# Cyclope GEN3 · H156 · Distribution électrique

Étude sur copies à partir de BG_WORK d7e5d50, dépôt initial propre. Fabrication et mise sous tension bloquées.

## Identité des références

Les [dix empreintes de contrôle](Identite.csv) sont identiques pour les quatre couches cuivre, les masques, la pâte, le contour et le perçage mixte. Seules les lignes de date des exports sont retirées. La sérigraphie diffère volontairement. Les zones de cette comparaison sont celles des PCB sauvegardés.

| Carte | ERC | DRC initial | DRC expérimental | Essai à 0,1016 mm |
|---|---|---|---|---|
| H154 | [0](H154-erc.json) | [108](H154-reference.json) | [0](H154-essai.json) | [12](H154-1016.json) |
| H155 | [0](H155-erc.json) | [108](H155-reference.json) | [0](H155-essai.json) | [12](H155-1016.json) |

Aucune ouverture ni divergence schéma–PCB. Le profil de référence signale 39 largeurs, 47 jeux et 22 retraits. Le troisième profil relève uniquement le minimum expérimental de 0,10 à 0,1016 mm sur copie temporaire. Reproduire avec Python 3 et KiCad CLI 9.0.8 via `python3 controle.py`. Aucun des profils ne vaut accord fabricant.

## Vérification indépendante du trajet batterie

À 20 °C, le [calcul par éléments finis](Bat.csv) donne **66,872 mΩ** de J3.1 à U1.33. Le [calcul par axes](Temoins.csv) donne **71,902 mΩ** en additionnant ρL/S et deux portions de tube dont les longueurs totalisent 1 mm. Il écarte la dérivation de C1. Il passe à 1,10 mΩ de l’estimation de 73 mΩ donnée dans la demande. Les axes traversent les pastilles et superposent partiellement les changements de largeur. La méthode surfacique compte le cuivre une seule fois et impose un potentiel uniforme aux contacts. Elle donne 6,13 mΩ de moins que l’estimation initiale. Ces méthodes ne constituent pas une mesure.

| Pas maximal en mm | Nœuds | R en mΩ |
|---:|---:|---:|
| 0,160 | 2 109 | 66,618 |
| 0,080 | 4 398 | 66,755 |
| 0,040 | 12 839 | 66,841 |
| 0,025 | 30 316 | 66,872 |

La dernière variation est de 0,046 %. L’incertitude de procédé dépasse cet écart numérique. Les contributions sous 1 A valent 2,242 mW sur F.Cu, 47,402 sur In2, 15,702 sur B.Cu et 1,527 dans les tubes. In2 représente 70,9 % de la perte directe. Élargir d’abord les étranglements de BAT sur In2 sous réserve de préserver la distribution V33. Vérifier également le tronçon arrière entre le connecteur et le premier via. Les deux vias de BAT assurent des transitions nécessaires au trajet actuel. Chaque tronçon actif porte le courant de branche entier.

### Méthode et limites

Le [solveur](cuivre4.py) lit le PCB avec pcbnew et remplit les zones en mémoire. Il réunit les polygones de pistes, zones, anneaux et pastilles par couche, retire les trous puis maille les feuilles avec Gmsh. Les contacts sélectionnés sont supposés équipotentiels sur leur empreinte. Les bords des trous sont équipotentiels séparément par couche. Les tubes relient ces bords par des résistances ρL/(périmètre × épaisseur). Les distances entre feuilles de 0,13 / 0,74 / 0,13 mm sont hypothétiques. Voir [procédés et sources](Procede.md).

Pour un courant unitaire, le système nodal détermine les partages dans les chemins parallèles. Une référence de potentiel par îlot ne crée aucune liaison entre îlots. Les deux bornes doivent appartenir à la même composante. Le résidu maximal de courant doit être inférieur à 0,1 µA et l’écart entre puissance injectée et pertes inférieur à 10 nW. Le [contrôle élémentaire](temoins.py) compare deux rectangles à leur solution analytique. Les films de soudure, résistances internes des circuits, connecteurs, pack, protection, faisceau et nappe sont exclus. Les pertes de cuivre valent RI² efficace et la chute instantanée vaut RI dans l’approximation résistive. Ces résultats ne déterminent pas la stabilité à découpage ni la température.

Pour reproduire, utiliser le Python de KiCad avec NumPy, SciPy, Shapely 2.2 et Gmsh 5.0.0, une seule simulation à la fois.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 temoins.py
H='0.16 0.08 0.04 0.025' python3 cuivre4.py Bat.csv BAT
```
