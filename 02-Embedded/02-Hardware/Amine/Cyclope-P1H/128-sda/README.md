# Cyclope GEN3 · H128 · Bus AXP2101 et démarrage

**Fabrication et mise sous tension interdites.** Le WROOM est relié à U1 par SDA et SCK. La compatibilité électrique des rappels avec le lot AXP2101 reste à établir. Il manque 26 liaisons, dont les départs AL1, AL2 et la liaison de PWROK à R89.

[Projet KiCad](KiCad/Cyclope.kicad_pro) · [Schéma PDF](Schema.pdf) · [PCB](KiCad/Cyclope.kicad_pcb) · [Plan interactif](Plan.html) · [Vue cuivre](Carte.svg) · [BOM](BOM.csv) · [Codes JLCPCB](Achats.csv) · [Exigences](exigences.md) · [AMDEC](AMDEC.csv)

## Contrôle électrique

| Indicateur | H127 | H128 |
|---|---:|---:|
| Connexions manquantes | 31 | 26 |
| Réseaux incomplets sur 99 | 22 | 19 |
| Vias traversants | 254 | 259 |
| Pistes cumulées en mm | 1 806,99 | 1 844,69 |
| Cuivre V33 en mm² | 532,57 | 526,41 |

[ERC](erc.rpt) sans erreur ni avertissement. [DRC et parité](drc.rpt) sans violation géométrique ni écart de schéma. Les [26 erreurs de connexion](Ouverts.csv) empêchent la validation. La [comparaison par réseau](Evolution.csv) ne montre aucune nouvelle coupure.

* SDA relie U1.39 à U4.24 via R12 et TP18 sur un réseau de 48,043 mm et cinq vias. SCK relie U1.40 à U4.25 avec R13 et TP19 sur 27,083 mm et trois vias. Les rappels sont en dérivation. Le routage de CC2 et PWRON a changé. La longueur de VBUS reste inchangée. C25 se rapproche de VREF de 0,278 mm. Le déplacement de C27 augmente la distance entre pastilles VRTC de 0,044 mm. Voir [découplage](Proximite.csv).
* PWROK rejoint TP28 sans via supplémentaire. Il manque le trajet vers R89. RESETB rejoint aussi U97, avec une interruption restante vers la commande. Les [onze voies DVP](Video.csv) restent continues. La plus forte variation de longueur vidéo est celle de A_D6, +0,498 mm. Recontrôler les fronts avec la nappe et le modèle réel des traducteurs.
* R27 au dos relie IO46 à son rappel de 10 kΩ par 1,899 mm de pistes. TP1 rejoint R33 sur 2,135 mm. Le pont R33 reste non monté, donc ce point de test ne donne pas accès à GPIO44 en configuration de série. TP17, masse, est déplacé près de U110. Mettre à jour le gabarit avant essai.
* Le [plan de masse](Plans.csv) conserve ses 68 vias proches du polygone principal. À 0,30 mm de largeur de test, V33 garde 24 vias proches du polygone principal sur 27. Mesurer les creux à la pointe radio avant de qualifier les étranglements. [Pistes d’alimentation](Puissance.csv) et [résistances DOVDD par branche](DOVDD.csv).

## Essai LTspice du bus direct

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

Le [diagnostic de passage](Obstacles.csv) cherche un trajet par paire du DRC sur une grille de 50 µm, avec F, B et In2 codées 0, 1 et 2. Il donne des indices de conflit. Une recherche infructueuse ne démontre aucune impossibilité. Traiter en priorité AL1, AL2 et les commandes caméra en conservant le retour GND sur In1. Qualifier les transitions USB et le comportement avant firmware.
## Montage et limites

Une seule carte de 51,50 × 19,55 mm, largeur locale de 20,45 mm, quatre couches et épaisseur de 1 mm. Les 166 empreintes incluent 135 CMS avec 50 codes, R33 non monté et 30 TP. Sont conservés ESP32-S3-WROOM-1-N16R8, AXP2101 et trois TXU0104RUTR. Passifs normalisés de 0402 à 0805. Le stock et le préassemblage JLCPCB restent à confirmer. Face aux 84 pièces et 34 codes annoncés en P1E, le surcroît est de 51 pièces et 16 codes sur le périmètre codé. La réduction de BOM reste ouverte.

Les [166 repères](Reperes.csv) sont visibles dans KiCad. Le contrôle par enveloppes Fab relève 35 recouvrements possibles et 34 textes à plus de 4 mm de leur origine. Contrôler leur lecture après assemblage. Le plan hors ligne permet de retrouver chaque référence sur les deux faces.

Les [jeux](Jeux.csv) proviennent des enveloppes simplifiées de H121. La tentative de placement de R23 en face avant pénétrait un appui de 0,50 mm. Au dos, le jeu avec la nappe passe de 1,64 à 0,900 mm. Le minimum général reste 0,30 mm. Le verrou ouvert de J2 conserve 1,635 mm et le guide de J3 0,767 mm. Vérifier l’orientation des contacts avant alimentation. La nappe H119 ne garde que 0,018 mm de longueur nominale et peut subir une interférence latérale de 0,03 mm. Essayer l’accès aux deux connecteurs depuis la même face, sans retourner la carte ni déposer la plaque.

La coque étudiée de 105,5 × 30 × 17 mm dépasse la cible de 5,5 × 1 × 1 mm hors pince. Le propriétaire n’a pas approuvé cet agrandissement. Vérifier la radio avec l’aluminium à 5,90 mm de l’antenne, les températures peau et cellule, l’étanchéité et la pince en vibration.

[Masse](Masse.csv) nominale héritée de 43,056 g. Avec le pack de 23 g, le scénario haut donne 51,044 g, soit une marge de −1,044 g. À 10 mg par pièce supplémentaire, il atteint 51,554 g. La masse réelle du cuivre et des composants reste à mesurer. La cible de 50 g au pire cas n’est pas démontrée.

## Reproduire les vérifications

Dans une copie du dépôt avec H121 et H127 voisins, exécuter successivement les commandes suivantes avec KiCad 9 et Python équipé de pcbnew, NumPy, Pillow, SciPy et Shapely.

```bash
bash essayer.sh
ltspice -b busH128.cir
bash verifier.sh
bash examiner.sh
python3 tester_plan.py
```

La première commande reconstruit le PCB à partir de H127 et remplit les plans. La deuxième relance LTspice sous Wine. La troisième contrôle le placement, les jeux, les plans et les 26 ouvertures attendues de cette révision. La quatrième requiert g++ C++20 et H124 pour le diagnostic. La dernière teste le plan dans Chrome. Dans l’archive autonome, utiliser seulement `bash check.sh` pour reproduire les contrôles KiCad.
