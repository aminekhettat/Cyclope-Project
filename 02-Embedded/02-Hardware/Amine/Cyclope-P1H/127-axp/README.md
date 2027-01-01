# Cyclope GEN3 · H127 · Horloge AXP2101 et alimentation caméra

**Ne pas alimenter ni fabriquer.** La copie H127 ferme SCK, REQ_D et DOVDD. RESETB rejoint U96 depuis J2, mais deux connexions restent ouvertes. SDA manque encore pour communiquer avec U1. Les rails AL1 et AL2 ne sont pas raccordés à leur source.

[Projet KiCad](KiCad/Cyclope.kicad_pro) · [Schéma PDF](Schema.pdf) · [PCB](KiCad/Cyclope.kicad_pcb) · [Plan interactif](Plan.html) · [Vue cuivre](Carte.svg) · [BOM](BOM.csv) · [Codes JLCPCB](Achats.csv) · [Exigences](exigences.md) · [AMDEC](AMDEC.csv)

## Contrôle électrique

| Indicateur | H126 | H127 |
|---|---:|---:|
| Connexions manquantes | 36 | 31 |
| Réseaux incomplets sur 99 | 25 | 22 |
| Vias traversants | 248 | 254 |
| Longueur cumulée hors vias en mm | 1 729,50 | 1 806,99 |
| Cuivre du plan 3,3 V en mm² | 594,21 | 532,57 |

[ERC](erc.rpt) sans erreur ni avertissement. [DRC et parité](drc.rpt) sans anomalie géométrique ni écart de schéma. Les [31 erreurs de connexion](Ouverts.csv) subsistent. La [comparaison exhaustive](Evolution.csv) ne montre aucune régression du nombre de coupures par réseau.

* R13 au dos près du WROOM et TP19 sur la face de U1 permettent de relier SCK sur 27,083 mm avec trois vias. Vérifier les fronts avec SDA raccordé. L'accès à TP19 reste à tester sur gabarit. La reprise de C26 de 0,10 mm réduit la distance entre pastilles VMID de 2,099 à 2,008 mm.
* Le passage de REQ_D a nécessité de décaler BTN3 et REQ_IO. Tester la commande avec action simultanée sur le bouton. Le passage de RESETB modifie A_HREF de 0,254 mm. Les [onze voies vidéo](Video.csv) restent continues. Les écarts calculés ne qualifient ni les traducteurs ni la nappe.
* Le plan GND reste réservé à In1. La [surface de cuivre](Plans.csv) de V33 diminue de 10,4 %. Les 27 vias V33 restent proches du même polygone sans érosion, 24 avec le test à 0,30 mm, comme sur H126. Le déplacement des étranglements reste à qualifier en charge. La distance nominale cuivre–bord de 0,50 mm des nouveaux vias DOVDD sur le bord supérieur ne comporte aucune marge supplémentaire sur la règle.

## Résistance du rail caméra

DOVDD alimente 21 pastilles sur plusieurs branches. Les 103,044 mm et les 14 vias représentent le réseau entier. La somme de 622 mΩ à 70 °C dans [Puissance.csv](Puissance.csv) compte toutes les branches en série. Pour étudier une charge unique, utiliser le [calcul nodal par destination](DOVDD.csv).

| Depuis la sortie U151.6 | Résistance à 70 °C | Chute pour 100 mA |
|---|---:|---:|
| J2.14, départ nappe | 95,37 mΩ | 9,54 mV |
| U97.1, traducteur | 175,73 mΩ | 17,57 mV |
| U109.5, logique distante | 315,03 mΩ | 31,50 mV |

Le [modèle](dovdd.py) assemble les résistances des pistes issues du PCB et résout la matrice de conductance. Hypothèses de cuivre externe 35 µm, interne 18 µm, métallisation de trou 20 µm, In2 à 0,67 mm, pastilles équipotentielles représentées par leurs rectangles. Les 100 mA servent uniquement à comparer les chemins, une destination à la fois. Il reste à intégrer les charges simultanées, le commutateur, le retour GND, J2, la nappe, la température réelle et les transitoires. Aucun nouveau calcul LTspice sur ce changement de tracé.

## Prochaines reprises

La [recherche de passages](Obstacles.csv) traite chaque paire du DRC séparément sur une grille de 50 µm. Les nombres donnent des échantillons de conflit et non des distances d’isolement. Les couches 0, 1 et 2 représentent F.Cu, B.Cu et In2.Cu. Une recherche infructueuse ne prouve aucune impossibilité. Pour SDA, examiner d’abord CC2 et IRQ à la sortie de U1 puis Q2 sur In2. Pour AL1 et AL2, préserver le découplage VSYS et la continuité d’In1. Valider chaque reprise par DRC complet.
## Montage et limites

Une seule carte de 51,50 × 19,55 mm, largeur locale de 20,45 mm, quatre couches et épaisseur de 1 mm. Les 166 empreintes incluent 135 CMS avec 50 codes, R33 non monté et 30 TP. Sont conservés ESP32-S3-WROOM-1-N16R8, AXP2101 et trois TXU0104RUTR. Passifs normalisés de 0402 à 0805. Le stock et le préassemblage JLCPCB restent à confirmer. Face aux 84 pièces et 34 codes annoncés en P1E, le surcroît est de 51 pièces et 16 codes sur le périmètre codé. La réduction de BOM reste ouverte.

Les [166 repères](Reperes.csv) sont visibles dans KiCad. Le contrôle par enveloppes Fab relève 36 recouvrements possibles et 34 textes à plus de 4 mm de leur origine. Contrôler leur lecture après assemblage. Le plan hors ligne permet de retrouver chaque référence sur les deux faces.

Les [jeux](Jeux.csv) proviennent des enveloppes simplifiées de H121. La tentative de placement de R23 en face avant pénétrait un appui de 0,50 mm. Au dos, le jeu avec la nappe passe de 1,64 à 0,900 mm. Le minimum général reste 0,30 mm. Le verrou ouvert de J2 conserve 1,635 mm et le guide de J3 0,767 mm. Vérifier l’orientation des contacts avant alimentation. La nappe H119 ne garde que 0,018 mm de longueur nominale et peut subir une interférence latérale de 0,03 mm. Essayer l’accès aux deux connecteurs depuis la même face, sans retourner la carte ni déposer la plaque.

La coque étudiée de 105,5 × 30 × 17 mm dépasse la cible de 5,5 × 1 × 1 mm hors pince. Le propriétaire n’a pas approuvé cet agrandissement. Vérifier la radio avec l’aluminium à 5,90 mm de l’antenne, les températures peau et cellule, l’étanchéité et la pince en vibration.

[Masse](Masse.csv) nominale héritée de 43,056 g. Avec le pack de 23 g, le scénario haut donne 51,044 g, soit une marge de −1,044 g. À 10 mg par pièce supplémentaire, il atteint 51,554 g. La masse réelle du cuivre et des composants reste à mesurer. La cible de 50 g au pire cas n’est pas démontrée.

## Reproduire les vérifications

Dans une copie du dépôt avec H121 et H126 voisins, exécuter successivement les commandes suivantes avec KiCad 9 et Python équipé de pcbnew, NumPy, Pillow, SciPy et Shapely.

```bash
bash essayer.sh
bash verifier.sh
bash examiner.sh
python3 tester_plan.py
```

La première commande reconstruit le PCB à partir de H126 et remplit les plans. La deuxième contrôle le placement, les jeux, les plans et les 31 ouvertures attendues de cette révision. La troisième requiert g++ C++20 et H124 pour le diagnostic. La dernière teste le plan dans Chrome. Dans l’archive autonome, utiliser seulement `bash check.sh` pour reproduire les contrôles KiCad.
