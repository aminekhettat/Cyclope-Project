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

## Première variante H156 sur copie

Le [PCB KiCad](KiCad/Cyclope.kicad_pcb) garde les 166 implantations et les 319 vias. Le script [largeur.py](largeur.py) évalue la distance entre les axes BAT et les conducteurs voisins, y compris le cuivre V33 déjà rempli. Les élargissements conservent une distance calculée de 0,158 mm ou plus et se font par pas de 20 µm. Les tronçons de moins de 0,20 mm et la face avant sont préservés. La liste des [19 modifications](Elargissements.csv) donne les coordonnées KiCad en mm.

| Test commun à 20 °C | H155 | H156 |
|---|---:|---:|
| [Résistance directe](Bat156.csv) à 25 µm de pas, mΩ | 66,872 | 62,277 |
| Perte sur In2 à 1 A, mW | 47,402 | 45,831 |
| Perte sur B.Cu à 1 A, mW | 15,702 | 12,678 |
| Chute directe à 1 A, cuivre à 70 °C, mV | 80,01 | 74,51 |
| Nombre de vias de BAT | 2 | 2 |

La réduction de 4,595 mΩ soit 6,87 % concerne le trajet positif seul. Le gain de puissance est de 4,595 mW par ampère carré à 20 °C. Les deux pas les plus fins diffèrent de 0,0091 mΩ sur H156. Le calcul à 70 °C utilise un coefficient de 0,00393/°C pour le cuivre. Ni 1 A ni 70 °C ne sont des mesures ou des consignes produit.

Le [comparatif des exports](Comparaison.csv) ne change que B.Cu et In2.Cu hors sérigraphie. Le [contrôle des polygones](Plans.csv) compare les surfaces brutes des zones remplies avant retrait des perçages. Variation nulle de GND et différence symétrique inférieure à 0,000001 mm² pour V33. Les pistes hors BAT restent identiques. La [liste des vias](Vias.csv) ne montre aucun gain à ce stade. Le marquage de révision devient H156.

[ERC](H156-erc.json) sans anomalie, aucune liaison ouverte, parité exacte. Les rapports [initial](H156-reference.json), [expérimental](H156-essai.json) et [à 4 mil](H156-1016.json) conservent respectivement 108, 0 et 12 écarts. Le script vérifie les descriptions, les objets et les positions des écarts. Les marges de fabrication, les retours en régime transitoire et la masse restent ouverts.

```bash
python3 variante.py
python3 parite.py
BOARD=KiCad/Cyclope.kicad_pcb H='0.16 0.08 0.04 0.025' python3 cuivre4.py Bat156.csv BAT
```

## Recherche de vias évitables

[detours.py](detours.py) identifie les paires par les extrémités de segments, avec une seule branche de transit entre deux vias ramenant le signal sur la couche initiale. GND et V33 sont exclus pour protéger les plans. Les [52 candidats](Detours.csv) ont tous au moins un obstacle en ligne droite. [passages.py](passages.py) cherche alors une région libre continue entre les centres des anciens vias dans un rectangle étendu de 3 mm. Ce filtre optimiste accepte tout angle et ignore les zones remplissables. Il ne prouve ni la routabilité à 45° ni l’absence d’autres solutions après déplacement.

| Jeu, retrait du bord | Piste d’essai | [Paires avec passage géométrique](Passages.csv) |
|---|---|---|
| 0,15 mm, 0,50 mm | 0,13 mm | Aucune |
| 0,15 mm, 0,30 mm | 0,13 mm | Aucune |
| 0,15 mm, 0,25 mm | 0,13 mm | ESP_EN |
| 0,11 mm, 0,25 mm | 0,13 mm | ESP_EN et DOVDD |

Une paire représente 0,63 % des 319 vias. Le détour ESP_EN exigerait un retrait inférieur à l’objectif de 0,30 mm. DOVDD exigerait un jeu inférieur à 0,15 mm dans cette recherche. Les deux options réduiraient les marges, sans preuve concernant les retours ou la séquence caméra. Conserver provisoirement les 319 vias, dont 68 de masse et 28 de V33. Gain retenu de 0 %. Ce résultat est local et ne constitue pas un minimum global. Les risques supplémentaires figurent dans l’[AMDEC](AMDEC.csv). Reproduire avec `python3 detours.py` puis `python3 passages.py`.

## Résistances de distribution et retours

Les [28 extractions](Convergence.csv) couvrent les [pistes et rails](Lignes.csv), les [retours](Retour.csv), le [plan V33](Plan33.csv), le [raffinement de la bobine](FinLX.csv) et les deux trajets BAT. Les réseaux autres que BAT sont communs aux deux cartes sous l’hypothèse de géométrie inchangée contrôlée par [parite.py](parite.py). Les contacts regroupés se partagent également le courant imposé. La répartition réelle entre contacts d’un connecteur devra être mesurée. Chaque ligne représente un essai isolé de 1 A. Les résistances d’un réseau partagé ne s’additionnent pas entre charges.

| Boucle à 20 °C | Aller en mΩ | Retour en mΩ | Total cuivre en mΩ |
|---|---:|---:|---:|
| Batterie H155 | 66,872 | 12,288 | 79,160 |
| Batterie H156 | 62,277 | 12,288 | 74,565 |
| J1 vers U1 via U2, hors U2 | 21,844 + 32,524 | 9,806 | 64,174 |
| U1.34 vers U3.10 | 36,901 | 17,324 | 54,225 |
| U3.6 vers U4.2 | 51,754 | 9,462 | 61,216 |

Le gain sur la boucle BAT est de 5,80 %. Au retour, le courant est injecté sur la plage exposée de U1, sans modèle interne de partage avec U1.3. Les 68 vias GND de la carte ne représentent pas 68 branches équivalentes. Le modèle trouve notamment un tronçon de tube portant le courant unitaire entier. GND a convergé sur trois maillages jusqu’à 102 501 nœuds. Pour tous les essais, le dernier écart relatif est inférieur à 0,86 %. Cette variation ne borne pas les incertitudes physiques. Les essais LX ne décrivent que la composante résistive continue.

Après les deux calculs BAT, lancer `bash suite.sh` en série. Les résultats GND enregistrés ont été obtenus avec l’ordre de factorisation initial MMD_AT_PLUS_A. Le script utilise désormais COLAMD pour réduire le coût du remplissage de la matrice. La validation vérifie la conservation du courant et de la puissance indépendamment de l’ordre.

## Transitoires du TPS63802

[Journal LTspice 26.2.1](Conversion.txt) avec chemins temporaires retirés, [circuit](conversion.cir), [résultats](Conversion.csv). Le calcul antérieur à la reprise a duré 6 135 s, quatre fils maximum déclarés. Les quatre points sont complets. Pour relire, utiliser `python3 depouiller.py`. Le script vérifie le circuit et les 68 mesures. Le lanceur [conversion.sh](conversion.sh) conserve le journal local et refuse de recalculer en présence de celui-ci ou de l’archive. Sur copie vierge sans résultats, utiliser le lanceur dans jetable.py, un cœur autorisé et priorité basse. Le modèle TI TRANS adapté de P1F est contrôlé par empreinte. Les avertissements de coefficient N des diodes limitent la confiance numérique.

| Cas simulé | Pic pack en A | Pic L1 en A | VIN min en V | SYS min en V | WROOM min et max en V |
|---|---:|---:|---:|---:|---:|
| H155 capture et TX | 0,700 | 1,269 | 2,972 | 3,016 | 3,261 à 3,349 |
| H156 capture et TX | 0,699 | 1,273 | 2,976 | 3,020 | 3,261 à 3,347 |
| H155 H07 | 1,124 | 2,021 | 2,749 | 2,832 | 3,149 à 3,477 |
| H156 H07 | 1,119 | 2,015 | 2,758 | 2,840 | 3,149 à 3,476 |

Une impulsion unique de 100 µs, fronts de 5 µs, suit le démarrage à vide et une précharge de 65 mA. Capture et TX imposent 355 mA au module, 120 mA supplémentaires en sortie du convertisseur et 140 mA sur SYS. H07 concentre les 858 mA agrégés au port WROOM pour éprouver ce chemin. Le pic historique de 2,18 A dans L1 appartient à un autre essai. Les moyennes et valeurs efficaces en A portent sur le plateau de 575 à 675 µs, les pics pack et SYS sur 570 à 680 µs et L1 sur tout le calcul. Le pic pack de démarrage avant 520 µs vaut 501 mA sur H156. Les minima WROOM portent sur la prise de charge et les maxima sur son retrait. À 759 µs les quatre sorties sont revenues entre 3,293 et 3,298 V. Ce retour ne prouve ni marge de phase ni absence d’oscillation à toutes charges.

Source 3,32 V, cellule 140 mΩ, protection 40, fils 20, contacts 40, power path 100. Les résistances PCB incluent leur retour une seule fois à 70 °C. Le silicium reste à 27 °C. L1 vaut 376 nH et 40 mΩ, hors cuivre LX du maillage initial, supérieur de 0,108 mΩ à 20 °C au calcul affiné. Le pont est de 280 et 49,9 kΩ. Les capacités et ESR sont des hypothèses effectives. La source ne reproduit ni seuil de coupure du pack ni logique AXP. La réserve de 3,77 mV sur SYS de H156 face à 3,016 V est calculée **avant** le trajet ALDOIN. Les seuls 140 mA dans 32,313 mΩ demandent déjà 4,52 mV en régime résistif. La caméra ne peut donc pas être garantie par ce test. Le test H07 ne sollicite pas ALDO.
