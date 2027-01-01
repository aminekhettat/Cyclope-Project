# Cyclope GEN3 · H124 M2 · Commandes et démarrage

**Carte incomplète. Ne pas fabriquer ni mettre sous tension.** M2 conserve l’implantation de H123 et remplace une portion de MCLK_ESP sur B.Cu par un passage sur In2.Cu. Ce changement libère la sortie ESP_EN de U301. Les liaisons locales sont routées avant les branches longues. Le plan de masse reste sur In1.Cu.

[Projet KiCad](KiCad/Cyclope.kicad_pro) · [Schéma](Schema.pdf) · [PCB](KiCad/Cyclope.kicad_pcb) · [Vue externe](Carte.svg) · [BOM](BOM.csv) · [Codes JLCPCB](Achats.csv) · [AMDEC](AMDEC.csv) · [Exigences](exigences.md)

## Décision de routage

| Contrôle | H123 S | H124 M2 |
|---|---:|---:|
| Connexions ouvertes | 51 | 44 |
| Réseaux incomplets | 30 | 29 |
| Vias traversants | 253 | 246 |
| Longueur de piste cumulée en mm | 1 622,84 | 1 679,81 |
| Ouvertures ESP_EN | 3 | 0 |
| Ouvertures SIO_D / SIO_C | 2 / 2 | 0 / 1 |
| Ouvertures DOVDD | 3 | 2 |
| Chaînes DVP continues | 11 sur 11 | 11 sur 11 |

[ERC](erc.rpt) sans violation. [DRC](drc.rpt) avec 44 ouvertures et 119 avertissements de sérigraphie, dont 50 sur cuivre exposé et 69 superpositions. Aucun autre type signalé et aucun écart de parité. [Liste des extrémités](Ouverts.csv) et [évolution réseau par réseau](Evolution.csv).

ESP_EN, GATE_PWDN, UART_TX et SIO_D sont raccordés. CLK2, CT1 et LED_A sont rouverts. AL2, PWROK, REQ_D et SCK ont plus de coupures. Réintroduire les anciens trajets tels quels créerait des [conflits de cuivre](Obstacles.csv). Les 101,069 mm cumulés et huit vias du réseau ramifié ESP_EN exigent une reprise. La continuité ne garantit ni un démarrage stable ni la recharge seule.

## Essais qui orientent la suite

- L’essai [B](essais/B.csv) sans les liaisons internes de V33 laisse 12 ouvertures sur ce plan. M2 conserve ces liaisons. [Plans](Plans.csv) après remplissage, une composante par alimentation interne. Le test de retrait géométrique de 0,15 mm par bord ne conserve que 25 des 27 vias V33 à proximité de la composante principale. Revoir ces passages et la référence de retour de MCLK_ESP. [Calculs de puissance](Puissance.csv) et [vidéo](Video.csv) sous les hypothèses de H123.
- [C](essais/C.csv) ferme les deux signaux SCCB mais laisse 64 connexions ouvertes. Dans M2, le tronçon manquant relie la broche 23 de U4 au groupe côté caméra. Les tentatives locales pour dégager GPIO44 et BTN3 ont déplacé les coupures vers SDA ou EN_CORE. Reprendre cette zone avec les points de test voisins et le découplage.
- [Z4](essais/Z4.rpt) ramène un isolement à 0,0989 mm pour 0,15 mm requis. [Z5](essais/Z5.rpt) court-circuite SIO_D et V33. Ces deux copies sont écartées. M2 a été restaurée et contrôlée à nouveau. Une extrémité pendante de 0,05 mm sur PG_MR dans M a été corrigée dans M2.
- Les deux ruptures DOVDD concernent C109 et R39. Fermer également RESETB, PWDN, les commandes des rails et le bus AXP avant toute qualification de séquence. La priorité suivante est de revoir les sorties de U1 sous la piste VSYS et les passages proches de U301. Ces obstacles sont géométriques. Aucun modèle LTspice supplémentaire n’a été utilisé ici.

## Intégration inchangée

[Contrôle](verification.txt) des positions de pastilles et des fonctions, schéma H123 et 166 repères conservés, dont 30 points de test, R33 non montée et 135 CMS sur 50 codes. Stock et pose JLCPCB non confirmés. WROOM N16R8, AXP2101 et trois TXU0104. Résistances et condensateurs de 0402 à 0805. Contour H72 de 51,50 × 19,55 mm avec largeur locale de 20,45 mm, quatre couches sur 1 mm.

[Jeux](Jeux.csv) sur volumes simplifiés H121. Minimum de 0,30 mm aux appuis et boutons, 0,767 mm au guide J3 et 1,635 mm au verrou ouvert de J2. Les réserves H119 restent de 0,018 mm en longueur avec interférence latérale possible de 0,03 mm. L’accès sans outil reste à éprouver. Coque d’étude non approuvée de 105,5 × 30 × 17 mm, aluminium à 5,90 mm de l’antenne. [Masse](Masse.csv) estimée de 43,056 g au nominal et 51,044 g au maximum avec pack de 23 g, soit 1,044 g de trop. La limite tout inclus, la thermique, les vibrations et l’étanchéité restent ouvertes.

## Reproduction

Dans une copie du dépôt avec H121 et H123 voisins, lancer `bash construire.sh` pour reconstruire M2 et ses tableaux. Outils KiCad 9, Python avec pcbnew, Shapely et g++ C++20. Pour contrôler le projet livré sans recalculer le cuivre, exécuter `bash check.sh`. Le script de comparaison vérifie le témoin M2. Les autres scripts de recherche et les rapports Z4 et Z5 documentent les essais écartés.
