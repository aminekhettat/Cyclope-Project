# Cyclope GEN3 · H126 · Commandes et caméra

**Ne pas fabriquer ni alimenter.** Cette copie de H125 conserve le schéma et rapproche le routage de sa cible. Il manque 36 connexions sur 25 réseaux. Les ouvertures concernent notamment les alimentations de la caméra, le bus du gestionnaire de batterie et la séquence de démarrage.

[Projet KiCad](KiCad/Cyclope.kicad_pro) · [Schéma PDF](Schema.pdf) · [PCB](KiCad/Cyclope.kicad_pcb) · [Plan interactif](Plan.html) · [Vue cuivre](Carte.svg) · [BOM](BOM.csv) · [Codes JLCPCB](Achats.csv) · [Exigences](exigences.md) · [AMDEC](AMDEC.csv)

## Contrôle électrique

| Résultat | H125 | H126 |
|---|---:|---:|
| Connexions manquantes | 43 | 36 |
| Réseaux incomplets sur 99 | 28 | 25 |
| Vias traversants | 244 | 248 |
| Longueur cumulée des pistes en mm | 1 692,41 | 1 729,50 |
| Cuivre du plan 3,3 V en mm² | 595,05 | 594,21 |

[ERC](erc.rpt) sans erreur ni avertissement. [DRC](drc.rpt) sans violation géométrique ni écart de parité. Les 36 ouvertures restent des erreurs. [Extrémités à raccorder](Ouverts.csv) et [comparaison par réseau](Evolution.csv). Aucune autre liaison n’a été rouverte.

* CT1 rejoint son condensateur sans via. C481 est décalé de 0,05 mm. La rotation de C482 raccourcit CT2 et permet de ramener AL2 de trois coupures à une. Il manque la liaison à U1.
* LED_A est raccordé après transfert de R23 au dos. VRTC et CHGLED restent ouverts. La fonction de signalisation ne peut donc pas être testée.
* ADC_A est raccordé sur 9,123 mm. Le passage au bord laisse 0,535 mm entre cuivre et contour nominal, soit 0,035 mm au-delà de la règle de 0,50 mm. Revoir la tolérance de détourage. REQ_D reste à prolonger vers le WROOM.
* DOVDD relie J2 à R39 en passant entre les vias d’horloge. Il manque la jonction côté C109. Le premier tracé croisait MCLK. La correction déplace le coude de MCLK et maintient la continuité des [onze voies DVP](Video.csv). Le calcul de décalage sur le seul PCB ne qualifie ni les trois TXU0104 ni la nappe. Vérifier également RESETB, PWDN et SIO_C avant tout essai de capture.

[Plans](Plans.csv) continus à largeur de test nulle. Le test géométrique à 0,30 mm ne rattache que 24 des 27 vias V33 à la zone principale. Vérifier les étranglements et les retours des signaux avant de figer In2. Les [calculs de pistes](Puissance.csv) restent indicatifs. Aucun nouveau modèle LTspice pour ces changements de géométrie. Priorité aux départs AL1, AL2, SCK et SDA de U1 avant les liaisons longues.

## Montage et limites

Une seule carte de 51,50 × 19,55 mm, largeur locale de 20,45 mm, quatre couches et épaisseur de 1 mm. Les 166 empreintes incluent 135 CMS avec 50 codes, R33 non monté et 30 TP. Sont conservés ESP32-S3-WROOM-1-N16R8, AXP2101 et trois TXU0104RUTR. Passifs normalisés de 0402 à 0805. Le stock et le préassemblage JLCPCB restent à confirmer. Face aux 84 pièces et 34 codes annoncés en P1E, le surcroît est de 51 pièces et 16 codes sur le périmètre codé. La réduction de BOM reste ouverte.

Les [166 repères](Reperes.csv) sont visibles dans KiCad. Le contrôle par enveloppes Fab relève 36 recouvrements possibles et 32 textes à plus de 4 mm de leur origine. Contrôler leur lecture après assemblage. Le plan hors ligne permet de retrouver chaque référence sur les deux faces.

Les [jeux](Jeux.csv) proviennent des enveloppes simplifiées de H121. La tentative de placement de R23 en face avant pénétrait un appui de 0,50 mm. Au dos, le jeu avec la nappe passe de 1,64 à 0,900 mm. Le minimum général reste 0,30 mm. Le verrou ouvert de J2 conserve 1,635 mm et le guide de J3 0,767 mm. Vérifier l’orientation des contacts avant alimentation. La nappe H119 ne garde que 0,018 mm de longueur nominale et peut subir une interférence latérale de 0,03 mm. Essayer l’accès aux deux connecteurs depuis la même face, sans retourner la carte ni déposer la plaque.

La coque étudiée de 105,5 × 30 × 17 mm dépasse la cible de 5,5 × 1 × 1 mm hors pince. Le propriétaire n’a pas approuvé cet agrandissement. Vérifier la radio avec l’aluminium à 5,90 mm de l’antenne, les températures peau et cellule, l’étanchéité et la pince en vibration.

[Masse](Masse.csv) nominale héritée de 43,056 g. Avec le pack de 23 g, le scénario haut donne 51,044 g, soit une marge de −1,044 g. À 10 mg par pièce supplémentaire, il atteint 51,554 g. La masse réelle du cuivre et des composants reste à mesurer. La cible de 50 g au pire cas n’est pas démontrée.

## Reproduire les vérifications

Dans une copie du dépôt avec H121 et H125 voisins, exécuter successivement les commandes suivantes avec KiCad 9 et Python équipé de pcbnew, NumPy et Shapely.

```bash
bash essayer.sh
bash verifier.sh
python3 tester_plan.py
```

La première commande reconstruit le PCB à partir de H125 et remplit les plans. La deuxième contrôle le placement, les jeux, les plans et les 36 ouvertures attendues de cette révision. La dernière teste le plan dans Chrome. Dans l’archive autonome, utiliser seulement `bash check.sh` pour reproduire les contrôles KiCad.
