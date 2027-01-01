# Cyclope GEN3 · H156 · Distribution électrique

[Synthèse et point de reprise](Synthese.md) · [Copie retenue dans KiCad](Angle/Cyclope.kicad_pro) · [Comparatif par réseau](Bilan.csv)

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
H='0.16 0.08 0.04 0.025' python3 reprise.py Bat.csv BAT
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
BOARD=KiCad/Cyclope.kicad_pcb H='0.16 0.08 0.04 0.025' python3 reprise.py Bat156.csv BAT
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

## Bilans par scénario

Lire le [comparatif des 27 trajets](Bilan.csv) avec les [phases](Phases.csv), les [sources](Sources.csv), les [courants par branche](Courants.csv), les [pertes](Pertes.csv) et les [marges aux récepteurs](Marges.csv). Reproduire en série avec `python3 scenarios.py && python3 marges.py && python3 thermique.py && python3 bilan.py` après dépouillement. Aucune mesure sur carte. Les résultats décimaux servent à comparer les versions, sans présumer la précision des composants.

- [ESP32-S3-WROOM-1](https://www.espressif.com/sites/default/files/documentation/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf), caractéristiques RF. 355 mA est une pointe en émission 802.11b. Les 95 mA de réception servent de proxy pour l’acquisition. Faute de trace synchronisée, ni la durée ni la consommation de traitement ne sont garanties. Le scénario à 5 Hz impose 140 ms à 5 mA, 40 ms à 95 mA, 19,9 ms à 355 mA puis 100 µs de simultanéité. Les charges caméra sont définies séparément dans [scenarios.py](scenarios.py). Le cas haut de [H150](../150-v33/Charge.csv) impose 200 mA sur DOVDD. Les deux cas soutenus répètent la même charge sans repos.
- Rendement U3 supposé 84 %, 65 % en veille. Hypothèses supplémentaires de 13 µA pour le module endormi, 10 µA sur V33, 121 µA côté SYS dont 100 µA pour U1. La LED de charge VRTC, R23, D9, CHGLED est majorée à 1,3 mA à partir des [36 essais H154](../154-chgled/Led.csv). Le courant réel dépend du lot AXP et de la LED. La visibilité reste ouverte.
- Cuivre à 0 ou 20 °C avec source 3,70 V, à 70 °C avec source 3,32 V. Le cas résistif ajoute une réduction fictive de section de 20 % à tous les chemins et porte la cellule de 140 à 400 mΩ. Les températures du cuivre ne constituent pas une plage autorisée de charge. Autres éléments identiques au banc TI. Sur USB, câble 150 mΩ, connecteur 50, protection 40, puis cuivre aller et retour. [JST ACH](https://www.jst.com/wp-content/uploads/2025/12/eACH-1.pdf) à confirmer avec les deux contacts du faisceau réel.
- [Profil initial U1](../84-vbus-axp/README.md). Le seuil de régulation 15h est pris à 4,36 V nominal, le plafond 16h de 1,5 A ne confère aucun droit USB. Le courant de charge 62h et la sonde TS dépendent du lot. Les scénarios de charge supposent une autorisation préalable à 500 mA ou 1 A et une demande de 320 mA, sans phase CV. La source alimente les charges avant de recharger, avec complément du pack si nécessaire. SYS est supposé à 4,4 V plafonné à VBUS moins 150 mV quand le pack ne débite pas. Ce modèle statique ne prédit pas la commutation réelle. Sur H156 à batterie basse et 500 mA autorisés, le pack fournit encore 227 mA sur le dernier créneau. Le courant signé moyen du pack est négatif en charge. La protection [TPS25947](https://www.ti.com/lit/ds/symlink/tps25947.pdf) avec 2,55 kΩ donne environ 1,31 A typique selon l’équation 7. Le disjoncteur ne règle pas ce budget.
- Le calcul de puissance constante résout la racine haute au port U3 avec résistance série et itération sur SYS. Le filtre marque les cas sous 3 V à BAT, 1,8 V à VIN, 4,36 V à VBUS actif ou 3,016 V à ALDOIN sollicité. Ce sont des seuils d’étude. Hors domaine, les nombres servent uniquement à détecter une insuffisance. La veille calculée à batterie basse vaut 156 µA et la capture cyclique 112 mA en moyenne, 202 mA efficaces, crête 773 mA. La différence avec LTspice inclut le rendement imposé et les capacités ignorées dans ce calcul.

### Température des pistes et marges

Dans Bilan, alimentation batterie basse sauf chemin USB et LED en charge active à 1 A autorisé. LX utilise le plateau de la simulation TI. Les vias sont répétés par trajet et comptés une seule fois dans [Vias.csv](Vias.csv). Chaque perte est Ieff²R de l’essai de port isolé. Ne pas additionner les lignes d’un même réseau partagé. La réserve à 10 °C est le courant lu moins le courant efficace. Le [graphique conservateur IPC-2152, p. 2](https://frontdoor.biz/HowToPCB/HowToPCB-extra/HowTo2152.pdf) est lu approximativement, par interpolation linéaire entre les points de [thermique.py](thermique.py). Les classes indiquent les courbes franchies. Une cellule vide indique une section hors domaine. Tout le courant est appliqué fictivement au segment le plus fin du réseau, même si le plan le contourne. Cette méthode donne une alerte, pas la température locale. En particulier, les 0,74 A efficaces de LX sur 100 µs ne sont pas un courant permanent. Vérifier en continu sous caméra et radio, au voisinage de U3, L1 et U2. Le déficit USB5 de 0,6 mA est inférieur à la résolution de lecture du graphique.

[Méthode des marges](marges.py). La matrice résistive passive donne |Zij| ≤ √(Rii Rjj). La somme en valeur absolue majore les interactions sur les ports modélisés. Les charges auxiliaires sont ramenées aux ports vidéo et IO. Les retours de U153 et des traducteurs sont approximés par ceux du connecteur. La nappe et J2 représentent ensemble 80 ou 250 mΩ par boucle à 25 °C, répartis en deux moitiés avec retour numérique partagé. Les hypothèses de [H48](../48-veille/README.md) sont complétées par 3,094 V en sortie basse U3, 450 mV sur D481, 500 mV de réserve LDO et 1,470 V en sortie basse U153. Seuils de calcul respectifs de 2,70 V, 2,60 V, 1,425 V et 3 V pour IO, analogique, cœur et WROOM. Le seuil IO est une cible système à vérifier aussi aux circuits logiques. Ce calcul ne modélise pas leur alimentation individuelle.

**Blocage caméra.** Avec ALDO à 2,716 V et interrupteur à 175 mΩ, les 160,91 mΩ de AL1 à 20 °C laissent passer au plus 47,6 mA pour respecter 2,70 V avant même la nappe et le retour. À 100 mA, l’interrupteur seul consomme 17,5 mV sur 16 disponibles. Aucun élargissement de AL1 seul ne garantit ce coin. Pour une capture sans émission à 20 °C et nappe courte, la borne IO est de 2,689 V et le cœur de 1,440 V. Avec émission simultanée, les bornes passent à 2,642 et 1,419 V. Ces bornes pessimistes ne démontrent pas une panne. Mesurer le courant réel, la tension minimale garantie du lot et la résistance de chaque liaison avant de changer de commutateur ou de consigne.

## Retours, antenne et intégration

[references.py](references.py) projette sur les plans remplis les [axes](Axes.csv) de [32 réseaux](References.csv) par carte. Les résultats sont identiques. Sur F.Cu et In2, le plan examiné est GND In1. Sous B.Cu, le plan adjacent est V33 In2. La colonne hors halo retire les disques de rayon 0,352 mm autour des vias du signal. Cette soustraction isole les coupures longues. Un plan V33 continu ne suffit pas à garantir le retour haute fréquence à GND. La distance au via GND le plus proche ne caractérise pas le chemin de découplage.

- USB_DP et USB_DM présentent 29,77 et 7,42 mm hors plan au-delà des halos. A_D2 atteint 11,04 mm et A_D1 10,36 mm, MCLK 0,64 mm. Les sommes de segments incluent les dérivations. Ne pas les convertir en retard différentiel. Reprendre en priorité la référence de ces tronçons, vérifier les transitions par simulation de ligne avec empilage fabricant puis par œil USB et mesures DVP au récepteur.
- LX1 et LX2 mesurent 1,86 et 1,88 mm sans via, avec GND sous leurs axes. Vérifier également les boucles pulsées des condensateurs et la sonde de retour, l’inductance parasite et les surtensions au banc.
- La zone de réserve d’antenne de U4 se termine à y = 62,95 mm, à 0,05 mm du contour nominal. La tolérance de fraisage dépasse ce jeu. Le [scénario H150](../150-v33/README.md) place l’aluminium à 5,90 mm. Vérifier le gain radio sur les deux côtés avec batterie et pince. Le placement et les accès J2 et J3 sont inchangés. Cela ne qualifie ni la nappe ni le montage sans vision.
- [Masse](Masse.csv). Différence d’aires BAT multipliée par 18 et 35 µm puis 8,96 mg/mm³. Le changement ajoute 0,332 mg. Les scénarios hérités de H154 conduisent à 55,555 g au pire, soit 5,555 g à récupérer hors incertitudes. Supprimer la plaque de 0,331 g seule serait insuffisant. La coque 105,5 × 30 × 17 mm reste hors cible de 5,5 × 1 × 1 mm.

## Boîtier fermé

[boitier.py](boitier.py) recoupe les températures de surface et de cellule des 32 essais H78 à 0,002 °C près puis applique le même réseau à huit nœuds à [256 scénarios](Boitier.csv). Sur deux heures, puissance moyenne interne égale à la puissance de la cellule idéale signée plus celle du port, moins la perte du câble externe. Cette convention suppose toute l’énergie radio dissipée localement. Les pertes de cellule et de charge et la puissance estimée du WROOM sont affectées séparément. Le solde reste au nœud carte, sans additionner de nouveau les pertes des branches. Répartition spatiale et résistances thermiques hypothétiques. La température cuivre des scénarios électriques est imposée, sans rétroaction. Aucun modèle de limitation thermique ni de fin de charge. Le maintien artificiel de la charge sur deux heures est un essai de contrainte.

| H156, source 3,70 V, contact ajusté | Air °C | Puissance W | Point local °C | Face peau °C | Cellule °C |
|---|---:|---:|---:|---:|---:|
| Capture et TX | 25 | 0,373 | 32,36 | 31,91 | 32,62 |
| Capture et TX | 35 | 0,373 | 41,03 | 39,32 | 40,14 |
| Charge seule 500 mA autorisés | 35 | 0,408 | 40,84 | 39,95 | 40,91 |
| Charge active 500 mA autorisés | 35 | 0,786 | 47,10 | 44,56 | 46,31 |

Le gain au point local en capture par rapport à H155 est inférieur à 0,003 °C. Une lame d’air de 0,35 mm réduit ce point à 40,13 °C à 35 °C ambiants mais porte le module de 45,04 à 46,61 °C. Aucun de ces résultats ne valide les critères exploratoires de [H78](../78-autonomie/README.md) à 35 °C. Avant essai humain, instrumenter un mannequin thermique, la cellule et les deux faces avec les profils réels, banc limité et arrêt indépendant. Vérifier les seuils du pack retenu. Étudier l’inhibition de la charge portée et la réduction du rapport cyclique.

## Séquences et défauts

[cas.py](cas.py) vérifie le journal de conversion puis traite chaque cas LTspice séparément en priorité basse, avec tous les fils épinglés à un même cœur. Le moteur annonce quatre fils maximum. Chaque journal texte commence par l’empreinte du circuit paramétré. Les journaux complets sont réutilisés. Les noms se terminent par les chiffres Option et Pire, dans cet ordre. Aucune répétition périodique de ces événements. Ce sont des modèles comportementaux, sans macro-modèle qualifié de U1 ou U2.

1. [Caméra](Camera.csv), [circuit](camera.cir). Option 0 représente C481 et C482 de 1 nF implantés. Option 1 reprend une pente 330 pF exploratoire de [H98](../98-commutateurs/sequence.csv) et [ses variantes](../98-commutateurs/ct.csv). Les trajets caméra sont communs aux deux cartes. Le coin 0 utilise 2,8 V, 20 °C et 80 mΩ de boucle. Le coin 1 impose 2,716 V, 70 °C et 294,2 mΩ. La séquence fixe IO à 1 ms, AV à 4 ms et cœur à 6 ms échoue avec 1 nF. IO vaut 1,35 à 1,40 V à 4 ms, AV est encore à zéro à 6 ms. Avec la pente plus rapide les deux contrôles passent, mais en charge auxiliaire IO tombe à 2,689 V au coin bas. Conserver 1 nF pour la comparaison et imposer des validations aval avant chaque étape. Le modèle commande la décharge en ordre inverse par des sources idéales. Il ne valide ni QOD, ni blocage inverse, ni injection par les GPIO.
2. [Entrée USB](Transition.csv), [circuit](transition.cir). Front 5 V en 10 µs et 0,5 µH ou 100 ns et 2 µH au coin 1. Sans écrêtage de D5, la pointe calculée en entrée U2 passe de 5,15 à 9,36 V et de 0,195 à 1,55 A malgré une source 5 V. Ce résultat à vide de protection est un indicateur de l’énergie à caractériser. La rampe imposée de 2 ms limite le courant de C4 à 25 mA, à confirmer avec C37 de 3,3 nF et les capacités sous polarisation. En option 0 la coupure de U2 laisse encore environ 4,58 V sur C4 après 100 µs. L’option 1 impose 100 mΩ de défaut et environ 10 µs de délai sans limitation interne. Les 10 à 12 A prospectifs ne sont pas un courant de défaut prédit du TPS259474L. Vérifier la décharge locale de C4, le verrouillage, la non-réinjection et la tenue de D5 sur support adapté. Aucun essai IEC ni garantie de coupure à 6 V.
3. [Transfert USB vers pack et retour](Transfert.csv), [circuit](transfert.cir). Option 0 H155, option 1 H156, délai de reprise 5 ou 50 µs. Charge constante équivalente du convertisseur de 1,866 W et 140 mA de caméra, source système plafonnée à 1 A sous condition d’autorisation. Le retrait à 100 µs ramène SYS de 4,310 à 2,983 V sur H155 et 2,988 V sur H156. Le minimum est en régime établi sur les deux délais. Sur H156 le pack atteint 773 mA, moyenne 624 mA et valeur efficace 685 à 687 mA sur 299 µs. Le retour USB à 400 µs rétablit 4,310 V à 699 µs. Le seuil historique de 3,20 V de H78 et le budget ALDO de 3,016 V échouent. Mesurer la coupure réelle du chargeur et le maintien de la veille fonctionnelle. Les quatre [essais initiaux écartés](Retrait.csv) avec [charge forcée](retrait.cir) ont convergé vers une tension initiale non physique de 1,117 V. La correction réduit la charge lorsque SYS baisse et initialise le solveur près du régime attendu.

## Admission CPU à la reprise

La règle révisée s’applique depuis la revue du pas de 0,212 mm par identifiants. [Journal](ChargeCPU.csv) en UTC. Les campagnes antérieures n’ont pas ces mesures. [charge_cpu.py](charge_cpu.py) lit la ligne globale de /proc/stat sur cinq secondes avant chaque admission. Seul idle est déduit, sans soustraire l’attente disque. Avec quatre cœurs logiques et une affinité d’un cœur le coût réservé vaut 25 points. Attente si la mesure manque, si Blender est actif ou si la somme atteint 70 %. Pendant le calcul, contrôle chaque seconde et suspension du seul groupe lancé en cas de surcharge. Reprise après une nouvelle fenêtre conforme. Ne jamais lancer Blender en parallèle. Le dépassement à 72,818 % sur le contrôle de géométrie a provoqué une suspension puis une reprise à 43,703 %.

Les commandes historiques décrivent les calculs. Pour reproduire un cas isolé de calcul ou de contrôle sur cette machine, utiliser `python3 charge_cpu.py nom_du_cas programme arguments` dans jetable.py. Les lanceurs [cas.py](cas.py), [conversion.sh](conversion.sh) et [reprise.py](reprise.py) incluent déjà cette admission avant chaque nouveau lancement. Le dernier découpe les extractions par réseau et maillage. Se limiter à un lanceur à la fois. Ne pas relancer un calcul dont le journal complet est présent.

## Copie retenue pour la suite des études

Ouvrir [Angle/Cyclope.kicad_pro](Angle/Cyclope.kicad_pro). Le sous-dossier distingue cette copie de [KiCad](KiCad/Cyclope.kicad_pro), témoin H156 avant reprise du couloir. Les deux portent le même marquage H156. Ne pas les envoyer en fabrication.

| Carte | ERC | Ouvertes et parité | DRC initial | Expérimental | Jeu 0,1016 mm | Jeu 0,11 mm |
|---|---:|---:|---:|---:|---:|---:|
| H155 et H156 initiale | 0 | 0 | 108 | 0 | 12 | non rejoué ici |
| H156 Angle | [0](Angle-erc.json) | 0 | [107](Angle-reference.json) | [0](Angle-essai.json) | [0](Angle-1016.json) | [32](Angle-110.json) |

Les [six essais de pas](Couloir.csv) replacent quatre pistes par rapport à SDA. [couloir.py](couloir.py) et [examiner.py](examiner.py) montrent que le pas 0,212 mm seul ajoute une violation nette au profil initial. [angle.py](angle.py) avance ensuite le raccord de ESP_EN de 25 µm sur la même couronne. Le bout reste dans le via. Vérifier son ancrage après toute édition. Les [12 segments](Angle.csv) modifiés sur In2 conservent leurs largeurs. Les longueurs cumulées changent de moins de 0,031 mm par réseau. Le minimum de 0,102 mm laisse seulement 0,4 µm au-delà de quatre mil. Les 107 écarts initiaux comprennent 39 largeurs, 46 isolations et 22 retraits. Le passage de 108 à 107 compte des paires d’objets et ne qualifie pas le procédé.

[retenir.py](retenir.py), arguments successifs `carte`, `erc`, `drc`, vérifie après remplissage puis relecture les positions, les 319 vias, les plans et les polygones de 17 alimentations et retours. Les fichiers de schéma, empreintes et règles restent identiques. Les matrices résistives, les sollicitations et les circuits de simulation sont donc identiques à H156 pour tous ces modèles. Les [bilans](Bilan.csv) et [transitoires](Conversion.csv) s’appliquent sans seconde exécution de LTspice. Les capacités mutuelles des signaux ne sont pas incluses. Confirmer l’immunité de ESP_EN et du séquencement devant les fronts des quatre voisins.

### Deux limites géométriques

- Le segment entre les centres de BOOT (105,65 / 80,795) et RUN (105,8 / 82,75) mesure 1,96075 mm. Les deux rayons de 0,20 mm laissent 1,56075 mm. Conserver entre eux CLR2_N à 0,13 mm et cinq pistes à 0,11 mm impose au moins 1,57 mm avec quatre jeux de 0,11 mm et trois de 0,15 mm. Il manque 9,25 µm avant toute marge et obliquité. Pour passer à 0,11 mm, déplacer une borne ou sortir un signal du couloir. Le calcul ne prouve pas l’impossibilité d’un routage différent.
- [bord.py](bord.py) déplace de 50 µm vers l’intérieur les horizontales critiques de VRTC et CHGLED sans réoptimiser les coudes. [24 violations](Bord.json) apparaissent, 15 d’isolation et 9 d’isolement des trous. À y = 63,7325 mm, le via de rayon 0,20 mm ne laisse que 0,1025 mm après une piste de 0,13 mm à 0,30 mm du bord. Il faudrait récupérer au moins 47,5 µm à chaque étranglement pour 0,15 mm. Le retrait réel conservé reste de 0,25 mm. Ne pas sacrifier ces vias GND et DOVDD sans recalcul complet.
