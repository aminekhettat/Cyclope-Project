# Cyclope GEN3 · H134 · Commande EN_IO

**Fabrication et mise sous tension bloquées.** Les trois commandes du WROOM passent par U301 et atteignent les trois interrupteurs caméra. RESETB, PWDN et SIO_C restent interrompus. Le 3,3 V dépend désormais d’un raccord sur la face arrière.

[Projet KiCad](KiCad/Cyclope.kicad_pro) · [Schéma PDF](Schema.pdf) · [PCB](KiCad/Cyclope.kicad_pcb) · [Plan interactif](Plan.html) · [Vue cuivre](Carte.svg) · [BOM](BOM.csv) · [Codes JLCPCB](Achats.csv) · [Exigences](exigences.md) · [AMDEC](AMDEC.csv)

## Vérification de la carte

| Indicateur | H133 | H134 |
|---|---:|---:|
| Connexions manquantes | 18 | 17 |
| Réseaux incomplets sur 99 | 14 | 13 |
| Vias traversants | 274 | 276 |
| Pistes cumulées en mm, arrondies | 2 002 | 2 038 |
| Cuivre V33 en mm² | 483,29 | 472,52 |

[ERC](erc.rpt) sans erreur ni avertissement. [DRC et parité](drc.rpt) sans violation géométrique ni écart de schéma. Les [17 erreurs de connexion](Ouverts.csv) persistent. La [comparaison par réseau](Evolution.csv) ne montre aucune nouvelle interruption. Les [onze voies DVP](Video.csv) restent continues.

## Routage et intégrité des commandes

EN_IO relie U301.3 à U151.3 sur 31,087 mm avec deux vias. Seule R27 se déplace de 0,10 mm en Y KiCad pour dégager le via VSYNC. Le jeu minimal entre pistes atteint 0,1528 mm face à EN_A sur un parcours dont 0,816 mm se situe à moins de 0,30 mm. Face à VSYNC et RUN, le minimum vaut 0,270 mm. Vérifier les fronts réels et les courants de retour pendant les transitions. Les [84 cas continus](Camera.csv) à J2 donnent les mêmes tensions arrondies que H133.

### Pont 3,3 V à contrôler

La première tentative isolait C113. Sur cette copie, une piste B.Cu de 0,18 mm relie les vias en (84,00 mm, 82,00 mm) et (85,45 mm, 82,75 mm). Les deux régions d’In2 communiquent par ce chemin. Le [calcul série](pont.py) couvre les 2,412 mm de piste et deux fûts de 1 mm, diamètre 0,20 mm et métallisation supposée de 20 µm. À 70 °C et sous 200 mA hypothétiques, la chute vaut 2,24 mV pour 35 µm de cuivre et 2,87 mV pour 25 µm. Les [douze cas](Pont.csv) excluent les plans, les transitoires et les tolérances des perçages. Mesurer la chute et l’ondulation à C113 et aux traducteurs en capture simultanée avec la radio. Rechercher un chemin In2 continu lors de la reprise du secteur.

### Couplage EN_A et EN_CORE étudié en H133

EN_A se trouve à 0,30 mm ou moins de la piste EN_CORE sur 11,521 mm. Leur écart minimal atteint 0,1528 mm. Le [banc LTspice](couplageH133.cir) évalue une transition de 0 à 3,3 V imposée sur une ligne voisine. L’autre ligne est ramenée à zéro par une résistance. Deux rampes de 0,5 et 2 ns, quatre capacités mutuelles de 0,2 à 2 pF et deux charges de 5 et 20 pF donnent les [48 cas](Couplage.csv) résumés ci-dessous.

| Rappel équivalent à zéro | Pic le plus élevé | Maximum 10 ns après la fin du front |
|---|---:|---:|
| 25 Ω | 0,311 V | < 0,001 V |
| 100 Ω | 0,674 V | 0,00285 V |
| 10 MΩ, défaut de commande simulé | 0,943 V | 0,94272 V |

Le [contrôle Python](couplage.py) confronte le [journal LTspice](couplageH133.log) à la solution analytique du même réseau RC. L’écart maximal est inférieur à 0,001 mV. Cela vérifie le calcul. Les capacités et résistances restent hypothétiques. Il manque le modèle des sorties, les protections internes, les paramètres extraits du circuit et les seuils garantis. La durée du pic et le comportement du récepteur doivent être vérifiés avant de décider si une séparation supplémentaire est nécessaire.

## Vidéo à contrôler après déplacement des vias

| Piste en sortie des traducteurs | H133 | H134 | Variation |
|---|---:|---:|---:|
| PCLK | 3,651 mm | 3,651 mm | 0 mm |
| HREF | 9,184 mm | 9,243 mm | +0,059 mm |
| VSYNC | 9,896 mm | 9,979 mm | +0,083 mm |

Ces trois pistes conservent chacune deux vias. Les longueurs des huit lignes de données sont inchangées. Le [scénario de propagation](Video.csv) donne des écarts de −72,1 à +58,2 ps par rapport à PCLK, avec 1 mm équivalent par via et une vitesse supposée de 0,15 mm/ps. Ce calcul exclut les délais des TXU0104, le câblage flexible et les caractéristiques temporelles du récepteur.

## Commandes de la caméra

U4.34 rejoint U301.9 sur REQ_D. Quand ESP_EN et REQ_D sont tous deux hauts, la porte ET doit activer EN_CORE sur U301.8. Ce réseau dessert U153.3, U109.2, U601.1 et TP29. Il totalise 71,979 mm de pistes et cinq vias. Le trajet vers U153 emprunte In2 puis la face avant. La piste vers TP29 reste au dos. In1 conserve son rôle de plan de masse.

Le [contrôle des commandes](commandes.py) vérifie les broches du schéma exporté, les résistances de la BOM et les ouvertures KiCad. Les [douze états attendus](Commandes.csv) décrivent la logique idéale. Sur la feuille F08, GPIO39 et GPIO40 ont chacun un rappel de 10 kΩ à la masse. GPIO41 utilise R153 de 4,7 kΩ. La continuité de la commande du cœur ne démontre ni les délais ni l’absence d’injection sur U109 lorsque DOVDD manque. Il faut mesurer les transitions au reset, à l’allumage et en arrêt forcé.

| Commande | Entrée WROOM | Ouvertures sur la requête | Ouvertures en sortie U301 |
|---|---|---:|---:|
| EN_CORE | GPIO41 | 0 | 0 |
| EN_A | GPIO40 | 0 | 0 |
| EN_IO | GPIO39 | 0 | 0 |

U4.33, GPIO40, rejoint U301.4 et la première pastille de R152. Le réseau REQ_A mesure 18,782 mm avec un via. R152 conserve sa valeur de 10 kΩ et son raccordement à la masse. Le rapprochement du rappel évite une longue dérivation vers le bord de la carte. Vérifier le niveau à U301 pendant le reset et avant toute configuration du WROOM.

## Placement hérité de H132 et voisinage

R152 tourne de 180° et se décale de +10,795 mm en X et −2,470 mm en Y KiCad. USB_DP passe entre ses pastilles. Le DRC accepte le passage. Les anneaux des vias GND et REQ_A restent à 0,055 mm des enveloppes des pastilles de même potentiel. Vérifier le masque chez le fabricant avant de conserver ce placement.

TP4 rejoint une piste ESP_EN existante. Son nouveau centre sur la face arrière est à X = 78,65 mm, Y = 76,40 mm. Le [jeu simplifié avec la nappe](Jeux.csv) atteint 0,613 mm. Il faut vérifier que le gabarit permet l’accès vertical sans toucher la nappe. Le jeu minimal global reste de 0,30 mm.

Le [contrôle de proximité](Voisinage.csv) mesure les portions de pistes d’un même côté ou d’une même couche distantes de 0,30 mm au plus entre bords. Il exclut les pastilles et les vias. Le seuil sert à repérer les zones à examiner. Il ne prédit pas la diaphonie.

* REQ_A longe REQ_D sur 7,157 mm et REQ_IO sur 5,821 mm selon ce critère. L’écart minimal entre pistes REQ_A et REQ_D est de 0,1528 mm.
* Le détour de USB_DP diminue de 0,117 mm et le via DM change de position. Seuls 0,758 mm des 48,110 mm de cuivre USB_DP sont à proximité de USB_DM sur la même couche. Ces longueurs cumulées incluent les branches. La continuité est établie, la paire reste à reprendre pour la qualité du signal.


## Quelle tension parvient à J2 ?

AL2 relie U1.19, C482.2, R36.1, TP23, C153.1 et U152.1. Son cuivre totalise 71,532 mm et huit vias, dont six nouveaux. Il passe près de C20 et C35 puis franchit la piste TS en face avant. Un passage direct au dos aurait croisé TS. Le retour de masse sur In1 reste libre de pistes de signal.

Les [84 scénarios continus](Camera.csv) considèrent une seule charge à J2, de 0 à 200 mA, à 20 ou 70 °C cuivre. Les valeurs de 0, 100 et 200 mΩ servent à mesurer la sensibilité à la résistance du commutateur. Elles ne constituent pas une garantie du fabricant. À 100 mA et 70 °C avec 100 mΩ pour U151 et U152, chaque commutateur actif dissiperait 1 mW.

| Rail | Départ supposé | Perte amont avec pont | Commutateur | Piste aval | Tension à J2 |
|---|---:|---:|---:|---:|---:|
| AVDD, broche 21 | 2,8 V | 32,90 mV | 10 mV | 2,82 mV | 2,7543 V |
| DOVDD, broche 14 | 2,8 V | 19,73 mV | 10 mV | 9,54 mV | 2,7607 V |
| DVDD, broche 15 | 1,5 V en sortie U153 | hors calcul | sans objet | 20,02 mV | 1,4800 V |

Le [modèle nodal](dovdd.py) emploie les segments de KiCad, les enveloppes des pastilles équipotentielles, 35 µm de cuivre externe, 18 µm interne et des trous de 0,2 mm métallisés sur 20 µm. Les résultats par charge isolée sont disponibles pour [AL2](AL2.csv), [AL1](AL1.csv), [AVDD](AVDD.csv), [DOVDD](DOVDD.csv) et [DVDD](DVDD.csv). Le [calcul à J2](camera.py) vérifie les composants et les connexions des ponts avant de cumuler les pertes.

Les deux ponts de 10 kΩ + 10 kΩ sont modélisés avec un ADC idéal. À 100 mA et 70 °C, le double de la lecture [ADC_A](MesureAL2.csv) surestime U152.1 de 1,42 mV et celui de [ADC_IO](Mesure.csv) surestime U151.1 de 14,16 mV. Mesurer aussi en aval. La marge garantie au capteur reste inconnue. Il manque la dispersion des régulateurs et des ponts, la charge des traducteurs, les transitoires, le retour de masse, les contacts et la nappe. Le modèle de chute continue reste celui de H130.

## Conséquences du passage d’AL2

C35, R1 et R2 remontent de 0,25 mm et C20 de 0,05 mm sur le dessin KiCad. La [distance de C35 à VSYS](Proximite.csv) augmente de 0,005 mm. Le premier essai comportait notamment un conflit SCK et GND. Le déplacement du via et la reprise de SCK ont résolu ce conflit. SCK passe de 27,552 à 27,728 mm.

VBUS et VSYS passent chacun à 0,18 mm sur 0,121 mm au voisinage du via AL2. À 0,20 mm sur cette portion, KiCad ne trouvait que 0,1472 mm de jeu pour 0,150 mm requis. Les [résistances cumulées des branches](Puissance.csv) à 70 °C passent de 45,97 à 46,68 mΩ pour VBUS et de 124,40 à 126,37 mΩ pour VSYS. Ces sommes ne représentent pas une résistance point à point. Contrôler les pointes et l’échauffement au banc.

Le [plan de masse](Plans.csv) reste continu. À 0,18 mm, 25 vias V33 sur 27 restent proches de la région principale d’In2. Les deux autres dépendent du pont arrière. À 0,30 mm, le test donne 68 sur 68 pour GND et 21 sur 27 pour V33. Sur les [276 vias](Percages.csv), la distance minimale du bord du trou à une enveloppe CMS est de 0,137 mm près de TP14, avec 0,037 mm côté anneau. Le via EN_IO près de U151.3 garde 0,050 mm côté anneau. Confirmer le masque et les tolérances de perçage.

## Essai LTspice du bus direct hérité de H128

Le [banc](busH128.cir) et son [journal](busH128.log) couvrent 30 cas. Le [contrôle Python](bus.py) vérifie le repérage, les rappels et les nets, puis compare les temps de montée à la réponse exponentielle à moins de 0,2 %. Hypothèses de sensibilité par ligne, sans modèle constructeur des entrées ni extraction de capacité du PCB. V33 vaut 3,0, 3,3 ou 3,6 V, le rappel 2 178 ou 2 222 Ω, la fuite 10 µA vers la masse et le drain actif 80 Ω. La capacité représente toute la ligne, gabarit compris.

| Capacité totale | Montée maximale 30–70 % | Marge sur 300 ns |
|---|---:|---:|
| 30 pF | 57,44 ns | +242,56 ns |
| 100 pF | 191,46 ns | +108,54 ns |
| 150 pF | 287,19 ns | +12,81 ns |
| 160 pF | 306,34 ns | −6,34 ns |
| 200 pF | 382,92 ns | −82,92 ns |

[Résultats complets](Bus.csv). Le modèle donne au pire 0,127 V à l’état bas, 1,585 mA absorbés et 14,21 ns de descente. La marge haute minimale simulée face à 0,75 × V33 est de 0,727 V côté ESP32. Les 30 cas respectent le seul critère de montée de 1 000 ns du mode standard. 20 sur 30 respectent les 300 ns du mode rapide, dont deux des six cas à 160 pF. Référence [NXP UM10204, tableau des caractéristiques temporelles](https://www.nxp.com/docs/en/user-guide/UM10204.pdf).

**Condition préalable au premier essai** — La table 5-5 étudiée en H02 caractérise le bus avec rappel à 1,8 V. La [présentation X-Powers](https://www.x-powers.com/en.php/Info/product_detail/article_id/95) ne garantit pas les niveaux à 3,3 V. Confirmer la compatibilité fonctionnelle et hors tension du lot. En cas d’incompatibilité, réexaminer la translation avant modification du schéma. Après confirmation, débuter à 100 kHz et mesurer les deux lignes, les acquittements et les retours hors alimentation. Le calcul RC ne prouve ni la conformité des broches ni la fréquence maximale du produit.

## Reprises à effectuer

Le [diagnostic de passage](Obstacles.csv) cherche un trajet par paire du DRC sur une grille de 50 µm, avec F, B et In2 codées 0, 1 et 2. Il donne des indices de conflit. Une recherche infructueuse ne démontre aucune impossibilité. Aucun passage trouvé pour RESETB. Reprendre ce réseau et les croisements de SIO_C avec BAT, BTN3, IRQ, SDA et V33 en conservant le retour GND sur In1. Qualifier les transitions USB et le comportement avant firmware.
## Montage et limites

Une seule carte de 51,50 × 19,55 mm, largeur locale de 20,45 mm, quatre couches et épaisseur de 1 mm. Les 166 empreintes incluent 135 CMS avec 50 codes, R33 non monté et 30 TP. Sont conservés ESP32-S3-WROOM-1-N16R8, AXP2101 et trois TXU0104RUTR. Passifs normalisés de 0402 à 0805. Le stock et le préassemblage JLCPCB restent à confirmer. Face aux 84 pièces et 34 codes annoncés en P1E, le surcroît est de 51 pièces et 16 codes sur le périmètre codé. La réduction de BOM reste ouverte.

Les [166 repères](Reperes.csv) sont visibles dans KiCad. Le contrôle par enveloppes Fab relève 35 recouvrements possibles et 35 textes à plus de 4 mm de leur origine. Contrôler leur lecture après assemblage. Le plan hors ligne permet de retrouver chaque référence sur les deux faces.

Les [jeux](Jeux.csv) proviennent des enveloppes simplifiées de H121. La tentative de placement de R23 en face avant pénétrait un appui de 0,50 mm. Au dos, le jeu avec la nappe passe de 1,64 à 0,900 mm. La distance entre la zone antenne et R22 vaut 1,011 mm. Le minimum général reste 0,30 mm. Le verrou ouvert de J2 conserve 1,635 mm et le guide de J3 0,767 mm. Vérifier l’orientation des contacts avant alimentation. La nappe H119 ne garde que 0,018 mm de longueur nominale et peut subir une interférence latérale de 0,03 mm. Essayer l’accès aux deux connecteurs depuis la même face, sans retourner la carte ni déposer la plaque.

La coque étudiée de 105,5 × 30 × 17 mm dépasse la cible de 5,5 × 1 × 1 mm hors pince. Le propriétaire n’a pas approuvé cet agrandissement. Vérifier la radio avec l’aluminium à 5,90 mm de l’antenne, les températures peau et cellule, l’étanchéité et la pince en vibration.

[Masse](Masse.csv) nominale héritée de 43,056 g. Avec le pack de 23 g, le scénario haut donne 51,044 g, soit une marge de −1,044 g. À 10 mg par pièce supplémentaire, il atteint 51,554 g. La masse réelle du cuivre et des composants reste à mesurer. La cible de 50 g au pire cas n’est pas démontrée.

## Reproduire les vérifications

Dans une copie du dépôt avec H121 et H133 voisins, exécuter successivement les commandes suivantes avec KiCad 9 et Python équipé de pcbnew, NumPy, Pillow, SciPy et Shapely.

```bash
bash essayer.sh
ltspice -b busH128.cir && ltspice -b couplageH133.cir
bash verifier.sh
bash examiner.sh
python3 tester_plan.py
```

La première commande reconstruit le PCB à partir de H133 et remplit les plans. La deuxième relance LTspice sous Wine. La troisième contrôle le placement, les jeux, les plans et les 17 ouvertures attendues de cette révision. La quatrième requiert g++ C++20 et H124 pour le diagnostic. La dernière teste le plan dans Chrome. Dans l’archive autonome, utiliser seulement `bash check.sh` pour reproduire les contrôles KiCad.
