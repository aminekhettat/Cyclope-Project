# Cyclope GEN3 · H154 · Premier routage complet

**Les 166 implantations de H153 sont conservées et KiCad ne détecte plus de liaison ouverte. Fabrication et mise sous tension restent bloquées.** Le profil de conception initial signale 108 écarts. La copie expérimentale doit encore être qualifiée. [H150](../150-v33/README.md) reste le témoin pour les règles et [H153](../153-vrtc/README.md) pour le placement.

[Projet KiCad](KiCad/Cyclope.kicad_pro) · [PCB](KiCad/Cyclope.kicad_pcb) · [Plan interactif](Plan.html) · [Vue des faces](Carte.svg) · [BOM](BOM.csv) · [Codes JLCPCB](Achats.csv) · [AMDEC](AMDEC.csv)

## Routage et contrôles

Le trajet de D9 à U1.1 passe sur B.Cu entre les pastilles de D6, puis rejoint la face avant près de SW1. TP21 reste raccordé. Le via SCK et les deux pistes de masse voisines ont été déplacés pour dégager le passage. Aucune piste de signal ne traverse In1. Le circuit conserve quatre couches et 1 mm d’épaisseur.

| Mesure | H153 | H154 |
|---|---:|---:|
| [Liaisons ouvertes](Ouverts.csv) | 1 | 0 |
| [Longueur CHGLED](Reseaux.csv), mm | 3,599 | 47,071 |
| Longueur SCK, mm | 29,077 | 28,959 |
| Vias | 318 | 319 |
| Longueur cumulée, mm | 2 443,54 | 2 487,04 |
| [Vias proches du plan principal au test de 0,30 mm](Plans.csv), GND puis V33 | 68/68 et 22/28 | 68/68 et 22/28 |

L’[ERC](erc.rpt) donne zéro erreur et zéro avertissement. La parité schéma–PCB est exacte dans les deux rapports. Le [DRC aux règles initiales](drc.rpt) recense 39 écarts de largeur, 47 d’espacement et 22 de retrait au bord. Le nombre d’écarts dépend de la segmentation des pistes.

Le [DRC expérimental](essai/drc.rpt) donne zéro violation avec les [règles d’essai](essai/Cyclope.kicad_dru). Les autorisations héritées concernent le couloir des cinq commandes sur In2 et VRTC. H154 ajoute pour CHGLED sur B.Cu un retrait minimal de 0,25 mm au bord, une largeur minimale de 0,11 mm et un jeu minimal de 0,14 mm contre D6. Les règles sont définies par réseau et couche. Le [contrôle complémentaire](valider154.py) vérifie aussi le secteur des pistes fines et les paires concernées. Le projet principal conserve les règles initiales. Aucun résultat ne vaut accord du fabricant.

Le [calcul sur les contours de pastilles](Jeux.csv) donne 0,1545 mm entre le cuivre du via SCK et C2.2, et 0,1565 mm entre le via CHGLED et SW1.2. Les marges au-delà de 0,15 mm sont étroites. Les [rectangles englobants](Percages.csv) sous-estiment le jeu aux angles arrondis. Revoir les retraits, la tolérance de fraisage, les retours de courant et le couplage avant de retenir ces tracés. Les deux courts tronçons GND de 0,16 mm doivent être contrôlés en charge.

## Sensibilité de l’indicateur de charge

Le [banc LTspice](ledH154.cir) reprend les hypothèses de diode de [H46](../46-vrtc/anodeH46.cir) avec R23 de 1,5 kΩ et les [résistances issues du routage](Boucle.csv). Le modèle suppose 35 µm de cuivre externe et 18 µm interne, 2 mΩ par via, un drain de 30 Ω, un rappel de 100 kΩ vers VRTC et 20 pF de ligne. Les cas 0, 1 et 2 représentent respectivement une liaison quasi idéale, la résistance à 20 °C et la résistance multipliée par 1,1965 à 70 °C. Seule la résistance de liaison varie avec cette température.

Dans les [36 simulations](Led.csv), la chute maximale de la boucle est de 0,763 mV et la perte maximale de courant de 0,483 µA. Avec VRTC à 1,8 V et une diode modélisée à 2,4 V sous 20 mA, le courant descend à 1,21 µA. À 3 V, il varie entre 575 et 949 µA dans le cas 2. Vérifier la tension au démarrage sans firmware, le comportement réel de CHGLED, la luminosité, la terminaison et la reprise de charge. Ce modèle de sensibilité ne caractérise ni l’AXP2101 ni la LED achetée. [Journal LTspice](ledH154.log)

## Avant fabrication

- Traiter les marges, le couplage et la paire USB. Confirmer l’empilage et les règles avec JLCPCB.
- Revoir les [repères](Reperes.csv). Le contrôle trouve 34 recouvrements possibles avec les enveloppes de fabrication et 39 textes à plus de 4 mm de l’origine. Le plan interactif permet de retrouver les 166 repères et les 30 points de test. Ajouter les mentions du projet et la révision après stabilisation du cuivre.
- Confirmer les 50 codes pour 135 pièces, les accès J2 et J3, l’antenne et l’intégration 3D. Le [scénario haut](Masse.csv) reste à 55,554 g avant pesée. Les 69 risques AMDEC restent ouverts.

## Reproduction

Conserver H153 et H154 côte à côte. Depuis H154, lancer `bash reproduire154.sh` avec KiCad CLI, Python pcbnew, Shapely, Chrome et LTspice sous Wine. Le script reconstruit les plans, compare les deux profils, contrôle les implantations et les jeux, teste le plan dans Chrome et rejoue les 36 cas. Son succès exige la reproduction des écarts connus du témoin.
