# Cyclope GEN3 · H129 · Alimentation caméra AL1

**Fabrication et mise sous tension bloquées.** Le routage relie les six pastilles d’AL1. Il reste 24 connexions ouvertes sur 18 réseaux, dont AL2 et les commandes caméra. Aucun composant ajouté.

[Projet KiCad](KiCad/Cyclope.kicad_pro) · [Schéma PDF](Schema.pdf) · [PCB](KiCad/Cyclope.kicad_pcb) · [Plan interactif](Plan.html) · [Vue cuivre](Carte.svg) · [BOM](BOM.csv) · [Codes JLCPCB](Achats.csv) · [Exigences](exigences.md) · [AMDEC](AMDEC.csv)

## Vérification de la carte

| Indicateur | H128 | H129 |
|---|---:|---:|
| Connexions manquantes | 26 | 24 |
| Réseaux incomplets sur 99 | 19 | 18 |
| Vias traversants | 259 | 263 |
| Pistes cumulées en mm, arrondies | 1 845 | 1 888 |
| Cuivre V33 en mm² | 526,41 | 507,64 |

[ERC](erc.rpt) sans erreur ni avertissement. [DRC et parité](drc.rpt) sans violation géométrique ni écart de schéma. Les [24 erreurs de connexion](Ouverts.csv) persistent. La [comparaison par réseau](Evolution.csv) ne montre aucune nouvelle interruption. Les [onze voies DVP](Video.csv) restent continues.

## Tension disponible à la caméra

AL1 part de U1.18 vers R35.1, C481.2, C151.1, TP22 et U151.1. Le réseau utilise 46,603 mm de pistes de 0,13 à 0,24 mm et six vias. Le [calcul nodal](dovdd.py) dissocie les branches. Les [résistances par destination](AL1.csv) supposent une seule charge à la fois. La somme de toutes les branches de [Puissance.csv](Puissance.csv) ne représente pas la résistance vers U151.

Le [calcul du biais](Mesure.csv) place le courant à U151.1 et conserve le pont R35 et R37 de 10 kΩ chacun. À 2,8 V, 100 mA et 70 °C, les pertes atteignent 5,38 mV à R35 et 19,54 mV à U151. Le firmware qui double la lecture ADC déduirait 2,7946 V pour 2,7805 V disponibles à l’entrée du commutateur. Le biais de 14,16 mV atteint 28,33 mV à 200 mA. Ces deux courants sont des hypothèses de calcul.

Le modèle continu suppose 35 µm de cuivre externe, 18 µm interne, une métallisation de 20 µm sur perçage de 0,2 mm, des pastilles équipotentielles simplifiées et un ADC idéal. Il exclut masse, transitoires, dispersion des résistances, chute dans U151 et [distribution aval](DOVDD.csv). La marge garantie à J2 reste inconnue. Vérifier la tension sous charge avant de retenir un seuil logiciel. Aucun nouvel essai LTspice sur cette révision.

## Effet sur le placement et les plans

R35 est réorientée à 90°. R35 et C35 avancent de 0,10 mm en X et C6 de 0,125 mm en Y. La [distance de C6 à VSYS](Proximite.csv) passe de 6,195 à 6,246 mm. VBUS passe de 23,590 à 23,963 mm. Son estimation cumulée à 70 °C passe de 44,51 à 45,97 mΩ. Revoir la boucle de découplage et la réponse aux pointes de courant.

Les [plans](Plans.csv) GND et V33 forment chacun un polygone. Au test de largeur de 0,30 mm, 68 vias GND sur 68 et 24 vias V33 sur 27 restent proches de la région principale. Ce test géométrique ne garantit pas la tenue électrique. Pour les [263 vias](Percages.csv), la distance minimale du bord du trou à une enveloppe rectangulaire CMS est de 0,137 mm près de TP14, avec 0,037 mm côté anneau. Confirmer le masque et les tolérances de perçage en revue de fabrication.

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

Le [diagnostic de passage](Obstacles.csv) cherche un trajet par paire du DRC sur une grille de 50 µm, avec F, B et In2 codées 0, 1 et 2. Il donne des indices de conflit. Une recherche infructueuse ne démontre aucune impossibilité. Traiter en priorité AL2 et les commandes caméra en conservant le retour GND sur In1. Qualifier les transitions USB et le comportement avant firmware.
## Montage et limites

Une seule carte de 51,50 × 19,55 mm, largeur locale de 20,45 mm, quatre couches et épaisseur de 1 mm. Les 166 empreintes incluent 135 CMS avec 50 codes, R33 non monté et 30 TP. Sont conservés ESP32-S3-WROOM-1-N16R8, AXP2101 et trois TXU0104RUTR. Passifs normalisés de 0402 à 0805. Le stock et le préassemblage JLCPCB restent à confirmer. Face aux 84 pièces et 34 codes annoncés en P1E, le surcroît est de 51 pièces et 16 codes sur le périmètre codé. La réduction de BOM reste ouverte.

Les [166 repères](Reperes.csv) sont visibles dans KiCad. Le contrôle par enveloppes Fab relève 35 recouvrements possibles et 34 textes à plus de 4 mm de leur origine. Contrôler leur lecture après assemblage. Le plan hors ligne permet de retrouver chaque référence sur les deux faces.

Les [jeux](Jeux.csv) proviennent des enveloppes simplifiées de H121. La tentative de placement de R23 en face avant pénétrait un appui de 0,50 mm. Au dos, le jeu avec la nappe passe de 1,64 à 0,900 mm. Le minimum général reste 0,30 mm. Le verrou ouvert de J2 conserve 1,635 mm et le guide de J3 0,767 mm. Vérifier l’orientation des contacts avant alimentation. La nappe H119 ne garde que 0,018 mm de longueur nominale et peut subir une interférence latérale de 0,03 mm. Essayer l’accès aux deux connecteurs depuis la même face, sans retourner la carte ni déposer la plaque.

La coque étudiée de 105,5 × 30 × 17 mm dépasse la cible de 5,5 × 1 × 1 mm hors pince. Le propriétaire n’a pas approuvé cet agrandissement. Vérifier la radio avec l’aluminium à 5,90 mm de l’antenne, les températures peau et cellule, l’étanchéité et la pince en vibration.

[Masse](Masse.csv) nominale héritée de 43,056 g. Avec le pack de 23 g, le scénario haut donne 51,044 g, soit une marge de −1,044 g. À 10 mg par pièce supplémentaire, il atteint 51,554 g. La masse réelle du cuivre et des composants reste à mesurer. La cible de 50 g au pire cas n’est pas démontrée.

## Reproduire les vérifications

Dans une copie du dépôt avec H121 et H128 voisins, exécuter successivement les commandes suivantes avec KiCad 9 et Python équipé de pcbnew, NumPy, Pillow, SciPy et Shapely.

```bash
bash essayer.sh
ltspice -b busH128.cir
bash verifier.sh
bash examiner.sh
python3 tester_plan.py
```

La première commande reconstruit le PCB à partir de H128 et remplit les plans. La deuxième relance LTspice sous Wine. La troisième contrôle le placement, les jeux, les plans et les 24 ouvertures attendues de cette révision. La quatrième requiert g++ C++20 et H124 pour le diagnostic. La dernière teste le plan dans Chrome. Dans l’archive autonome, utiliser seulement `bash check.sh` pour reproduire les contrôles KiCad.
