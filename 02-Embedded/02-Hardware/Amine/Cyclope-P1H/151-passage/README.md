# Cyclope GEN3 · H151 · Essai de passage GPIO12

**Référence conservée [H150](../150-v33/README.md). Variante de recherche H151.** La fabrication et la mise sous tension restent bloquées. Trois connexions sont ouvertes, GPIO12, VRTC et CHGLED.

[Projet KiCad](KiCad/Cyclope.kicad_pro) · [Schéma PDF](Schema.pdf) · [PCB](KiCad/Cyclope.kicad_pcb) · [Plan interactif](Plan.html) · [Vue cuivre](Carte.svg) · [BOM](BOM.csv) · [Codes JLCPCB](Achats.csv) · [Exigences](exigences.md) · [AMDEC](AMDEC.csv)

## Essai sur copies temporaires

[Le script](passage.py) insère une piste isolée de 0,13 mm de large sur In2, entre X 104,60 et 107,05 mm à Y 81,05 mm. Il recalcule les zones, lance le DRC avec parité et vérifie l’empreinte SHA-256 du PCB source. Ce segment de 2,45 mm est absent des deux cartes conservées.

| Résultat | H150 | H151 |
|---|---:|---:|
| Contacts entre réseaux distincts sur la copie d’essai | 2 | 0 |
| Croisements sur la copie d’essai | 2 | 0 |
| Autres défauts de distance sur la copie d’essai | 3 | 0 |
| Avertissement de piste isolée sur la copie d’essai | 1 | 1 |
| Connexions ouvertes sur la carte conservée | 3 | 3 |

Le [DRC d’essai H150](PassageH150.rpt) signale notamment BOOT et IO45_PD. Sur la [copie d’essai H151](PassageH151.rpt), il reste l’avertissement lié aux extrémités libres et quatre connexions ouvertes, dont celle créée par le segment isolé. Les [mesures aux extrémités](Passage.csv) donnent 0,165 et 0,170 mm. Un prolongement rectiligne de 0,10 mm de chaque côté ramènerait les jeux à 0,075 mm près de IO45_PD et 0,117 mm près de CLR2_N, sous les 0,15 mm requis. La traversée complète reste à résoudre.

## Décision de conception

Le déplacement de R13 et la reprise de BOOT, ARM38, SCK, SDA et des commandes de U601 préservent les 315 vias, les 11 voies vidéo et les 30 accès de sonde. Sur le PCB sauvegardé, [ERC](erc.rpt) vierge, [DRC avec parité](drc.rpt) limité aux trois ouvertures. Les pistes totalisent 2 355,33 mm.

| Indicateur | H150 | H151 |
|---|---:|---:|
| Vias V33 proches du cuivre principal à 0,300 mm | 22/28 | 22/28 |
| Même contrôle à 0,305 mm | 22/28 | 12/28 |
| Résistance locale In2 à 20 °C, pas de 5 µm | 9,95 mΩ | 10,38 mΩ |
| Longueur BOOT | 9,246 mm | 11,565 mm |
| Longueur de ARM_N à 0,30 mm ou moins de CLR2_N | 2,075 mm | 3,610 mm |

Les [résultats de résistance](Resistance.csv), la [marge de largeur](SeuilPlan.csv) et le [voisinage des commandes](Voisinage.csv) motivent le maintien de H150. Ne reprendre cette variante que si un trajet complet compense ses inconvénients et si le couplage et la distribution sont maîtrisés. Les calculs LTspice hérités de H149 portent sur les composants du réseau de temporisation. Ils ne valident pas le couplage de cette nouvelle géométrie.

Pour reproduire dans le dépôt, garder H121, H124, H143 et H148 à H150 disponibles. Exécuter `bash essayer.sh`, `bash examiner.sh`, `bash verifier.sh` puis `python3 tester_plan.py`. Le test de passage s’exécute dans le vérificateur.

## Historique H150

## Correction du routage

Le déplacement de R112 et R113 de 0,20 mm et de R5 de 0,08 mm libère le passage du via SCK. Les pistes USB voisines suivent le déplacement. Le décalage du via SCK de 0,1975 mm élargit le passage du cuivre V33 sur In2 face à ARM_N. R13 revient à 0°. Le [jeu entre son anneau de via et la pastille](Percages.csv) passe de 0,011 à 0,105 mm. Il reste 0,025 mm sur la même masse près de C8 et R5. Contrôler le masque et le procédé de perçage avec le fabricant.

| Contrôle | H148 | H149 | H150 |
|---|---:|---:|---:|
| Connexions manquantes | 4 | 3 | 3 |
| Vias traversants | 319 | 315 | 315 |
| Vias proches de la région principale V33 à 0,30 mm | 22 | 12 | 22 |
| Surface de cette région en mm² après érosion | 223,14 | 119,60 | 225,41 |
| Résistance locale estimée à 20 °C en mΩ | 8,90 | 13,18 | 9,95 |

L’[ERC](erc.rpt) est vierge. Le [DRC avec parité](drc.rpt) signale uniquement les trois ouvertures. La [carte](KiCad/Cyclope.kicad_pcb) comprend 2 352,45 mm de pistes. CLK2 reste locale, 1,645 mm sans via. Les onze voies vidéo et les 30 accès de sonde sont conservés. [Les repères](Reperes.csv) sont à rapprocher des composants, notamment TP18 à 17,899 mm. L’écart entre les longueurs cumulées USB_DP et USB_DM vaut 8,363 mm. Revoir la paire et les retours avant qualification.

## Vérification de la marge

La [correspondance des 28 vias](Distribution.csv) identifie les deux déplacements de H149 par leurs pastilles voisines U601.10 et U601.14. Aucun des 22 points de H148 ne disparaît. Le [balayage](SeuilPlan.csv) donne encore 22 à 0,310 mm et seulement 15 à 0,315 mm. Les 10 µm supplémentaires observés au test géométrique ne constituent pas une tolérance de fabrication garantie. La masse reste réservée sur In1 et les 68 vias GND restent proches de sa région principale à 0,30 mm.

Le [calcul de résistance](resistance.py) extrait le cuivre rempli de In2 dans une fenêtre de 6,5 × 4,3 mm entre les anneaux proches de U601.10 et C11. Il impose deux potentiels aux anneaux et isole les bords de la fenêtre. Chaque côté commun de deux cellules conduit selon la conductance de feuille. Le script vérifie un rectangle de cinq carrés, la conservation du courant et trois maillages de 20, 10 et 5 µm. Les résultats à 10 et 5 µm diffèrent de moins de 2 % pour chaque variante.

Les [résultats](Resistance.csv) supposent 18 µm de cuivre, une résistivité à 20 °C de 1,724 × 10⁻⁸ Ω·m et un coefficient thermique de 0,00393 par degré. Au pas de 5 µm, la résistance diminue de 24,5 % par rapport à H149 et dépasse encore H148 de 11,9 %. Pour 500 mA imposés localement à 80 °C, la chute calculée est de 6,15 mV. L’essai exclut les autres couches, les fûts et les charges réelles. Il reste à mesurer la tension aux bornes du WROOM et l’échauffement du produit fermé.

## Reproduction

Dans le dépôt avec H121, H124, H143, H148 et H149 disponibles, exécuter `bash essayer.sh`, `bash examiner.sh`, `bash verifier.sh` puis `python3 tester_plan.py`. Le modèle passif de CLK2 reste celui de H149 avec les mêmes composants. Les contrôles relisent son journal LTspice. Les nouvelles mesures concernent le cuivre.

## Historique H149 · Temporisation de CLK2

**Copie expérimentale. Fabrication et mise sous tension bloquées.** Trois liaisons manquent. La distribution de V33 régresse au test de largeur. Conserver H148 comme témoin.

[Projet KiCad](KiCad/Cyclope.kicad_pro) · [Schéma PDF](Schema.pdf) · [PCB](KiCad/Cyclope.kicad_pcb) · [Plan interactif](Plan.html) · [Vue cuivre](Carte.svg) · [BOM](BOM.csv) · [Codes JLCPCB](Achats.csv) · [Exigences](exigences.md) · [AMDEC](AMDEC.csv)

| Indicateur | H148 | H149 |
|---|---:|---:|
| Connexions manquantes | 4 | 3 |
| Vias traversants | 319 | 315 |
| Pistes cumulées en mm | 2 370,34 | 2 351,85 |
| ARM38 en mm | 70,897 | 51,759 |
| ARM_RC en mm | 10,560 | 2,083 |
| Cuivre de masse sur In1 en mm² | 856,59 | 863,66 |
| Vias V33 proches du cuivre principal à 0,30 mm | 22/28 | 12/28 |

## Résultats KiCad

[ERC](erc.rpt) vierge, [DRC et parité](drc.rpt) sans violation géométrique ni écart de schéma. Les [ouvertures](Ouverts.csv) sont GPIO12, CHGLED et VRTC. Les [obstacles](Obstacles.csv) sont estimés sur grille arrondie à 50 µm. Les contrôles KiCad portent sur les coordonnées réelles.

R112, R113 et C112 rejoignent U601 sur la face arrière. R13 pivote de 5,5°. TP30 reprend la position de TP25 qui passe devant près de U161. Les [accès projetés](AccesTP.csv) de TP25 et TP30 valent 0,450 et 0,375 mm. Les [jeux](Jeux.csv) restent positifs. Confirmer l’accès physique de la sonde, la nappe et les deux connecteurs en CAO. La coque et la masse haute dépassent encore les objectifs.

[CLK2](Liaisons.csv) relie R113.2 à U601.11 sur 1,562 mm sans via. Le retrait du tracé ARM38 sur In1 rétablit la référence de masse sous ADC_A et AL2 à moins de 0,001 mm du témoin H143 selon les [projections](Retours.csv). Sur Q2, la longueur hors plan augmente de 0,714 mm avec le nouveau via de TP30. Vérifier aussi les retours USB et le couplage des pistes déplacées.

## Contrôle bloquant de V33

Le [balayage géométrique](SeuilPlan.csv) retire une demi-largeur sur les bords du cuivre puis teste la proximité des vias au plus grand polygone. À 0,180 mm, 26 vias sur 28 restent proches. À 0,185 mm, ce nombre tombe à 15. À 0,300 mm, deux régions de 119,60 et environ 106 mm² sont séparées autour du via SCK sur In2. Ce résultat signale un étranglement. Le plan réel reste connecté par le cuivre et les ponts. Ce calcul ne prédit ni courant admissible ni échauffement.

Reprendre en priorité le passage entre SCK et ARM_N. Vérifier le [jeu anneau–CMS](Percages.csv) de 0,011 mm près de R13.1 sur le même signal. La mesure utilise le rectangle orienté qui englobe la pastille arrondie. Faire contrôler ce jeu et la rotation de R13 par le fabricant. Reprendre les [repères](Reperes.csv) éloignés avant impression.

## Simulation du réseau passif

Le [banc LTspice](clkH149.cir), son [journal](clkH149.log) et les [18 cas](Temporisation.csv) couvrent trois combinaisons corrélées de résistances à ±1 % et capacité à ±5 %, deux charges de 5 et 20 pF et trois courants imposés de −1 à +1 µA. Une source idéale de 3,3 V attaque 47 kΩ, 4,7 nF et 4,7 kΩ. Le délai entre le milieu du front d’entrée et les repères de 70 % en montée et 30 % en descente varie de 239,94 à 296,03 µs. L’écart au calcul à deux pôles reste sous 0,1 µs.

Ces repères sont conventionnels. Le banc ne modélise ni les seuils réels de la bascule ni les protections d’entrée, la température ou le couplage distribué. Les excursions simulées proches de −52 mV et 3,352 V résultent du courant imposé. Les autres bancs archivés restent des études de sensibilité antérieures.

## Reproduction H149

Depuis ce dossier dans le dépôt, exécuter `bash essayer.sh`, `ltspice -b clkH149.cir`, `bash examiner.sh`, puis `bash verifier.sh`. Le dernier contrôle doit actuellement signaler la régression V33. Le plan interactif se teste séparément avec `python3 tester_plan.py`.

## Historique H148

| Indicateur | H147 | H148 |
|---|---:|---:|
| Connexions manquantes | 4 | 4 |
| Vias traversants | 320 | 319 |
| Pistes cumulées en mm | 2 374,75 | 2 370,34 |
| Pistes BOOT en mm | 13,603 | 9,110 |
| Marge de sonde de TP3 en mm | 0,375 | 0,615 |

[ERC](erc.rpt) vierge. Le [DRC avec parité](drc.rpt) ne signale que les [quatre connexions manquantes](Ouverts.csv). Priorité à CLK2 et GPIO12 pour pouvoir contrôler la séquence caméra, puis à CHGLED et VRTC. Le [diagnostic](Obstacles.csv) estime les obstacles sur des trajets candidats. Il ne prouve pas l’impossibilité du routage.

TP3 rejoint le tracé existant de BOOT côté arrière. Le détour de IO45_PD évite la pastille et le via SCK. Les [30 accès de sonde](AccesTP.csv) gardent une marge positive en projection. Vérifier sur carte équipée le contact de TP3 près de C601 et l’identification des repères éloignés, notamment U601 à 17,579 mm. Aucune modification du schéma, de la BOM, du contour ou des onze voies vidéo.

Les [plans](Plans.csv) conservent 69 vias GND sur 69 et 22 vias V33 sur 28 au contrôle géométrique de largeur 0,30 mm. Les réserves électriques, mécaniques et thermiques de H147 restent ouvertes. Les simulations citées dans l’historique concernent leurs versions respectives.

## Historique H147 · Horloge ARM_N

| Indicateur | H146 | H147 |
|---|---:|---:|
| Connexions manquantes | 5 | 4 |
| Réseaux incomplets sur 99 | 5 | 4 |
| Vias traversants | 314 | 320 |
| Pistes cumulées en mm | 2 345,40 | 2 374,75 |
| Masse In1 en mm² | 858,39 | 856,20 |
| Cuivre V33 en mm² | 405,41 | 394,14 |

[ERC](erc.rpt) vierge, [DRC et parité](drc.rpt) sans anomalie géométrique ni écart de schéma. Les [quatre ouvertures](Ouverts.csv) sont CHGLED, CLK2, GPIO12 et VRTC. Les [passages estimés](Obstacles.csv) rencontrent encore des pistes existantes. Les 166 implantations, la nomenclature de 50 codes pour 135 pièces, les onze voies vidéo et les [jeux mécaniques](Jeux.csv) restent identiques. La coque de 105,5 × 30 × 17 mm dépasse la cible. La [masse haute](Masse.csv) dépasse 50 g de 5,554 g.

## Raccordement et alimentation

Le [contrôle de cuivre](Liaisons.csv) trouve les deux contacts de ARM_N reliés et U601.11 encore isolée. ARM_N mesure 31,119 mm avec cinq vias. Un sixième via alimente PRE1. Le premier tracé interrompait V33 entre D1 et PRE1. La reprise du passage de SIO_C, de la distribution V33 et des vias autour de U601 rétablit la continuité. La première géométrie continue laissait seulement 9 des 28 vias V33 proches du cuivre principal au test de largeur de 0,30 mm. Après les corrections autour de SCK, RESETB et du blindage de J1, le [test des plans](Plans.csv) retrouve 22 sur 28, dont les 21 précédents en tenant compte du déplacement de PRE2. À 0,18 mm, il en retrouve 26 sur 28. Les deux autres conservent leur pont arrière. GND conserve 69 vias sur 69 à 0,30 mm. Le passage expérimental ARM38 sur In1 reste à qualifier.

Les [perçages](Percages.csv) imposent une vérification d’assemblage près de C8.2. Le jeu est de 0,025 mm au bord de l’anneau et de 0,125 mm au trou sur la même masse. Le test de largeur n’établit pas à lui seul la capacité en courant. La surface V33 a diminué de 11,27 mm² et la région principale après érosion à 0,30 mm passe de 237,09 à 223,14 mm². Contrôler la chute de tension en émission radio et au démarrage de la caméra.

Les [axes des pistes côté face](Retours.csv) déjà présents conservent au moins leur couverture de masse de H146. Les 1,0515 mm hors plan de ARM_N sont contenus dans les dégagements de ses propres vias. Parmi les [modifications](Evolution.csv), SIO_C passe à 29,331 mm, SDA à 52,838 mm et USB_DM à 37,974 mm contre 48,110 mm pour USB_DP. La paire USB et le couplage près de ARM38 restent à qualifier. Le nouveau minimum entre ARM38 et USB_DM est de 0,1528 mm.

## Risque de fausse horloge

Avec les entrées câblées sur la carte, la [table 7-1 du SN74LVC1G97](https://www.ti.com/lit/ds/symlink/sn74lvc1g97.pdf) donne ARM_N = NON ARM38 pour U111 et CLR2_N = RUN ET GPIO12 pour U110. Le [contrôle logique](armn.py) vérifie ces deux fonctions et les numéros de broches. Les pistes de CLR2_N et ARM_N présentent un jeu minimal de 0,170 mm et restent à 0,30 mm ou moins sur 3,337 mm de ARM_N selon le [calcul de voisinage](Voisinage.csv).

Le [banc LTspice](armnH147.cir) applique un front de 3,3 V en 0,5 ou 3 ns sur CLR2_N. ARM_N est initialement basse. Le banc balaie trois couplages hypothétiques de 0,1 à 2 pF et deux charges de 5 ou 15 pF. Les résistances de sortie sont des hypothèses de sensibilité. Le cas à 1 MΩ représente une perte de commande.

| Résistance de maintien | Pic maximal sur ARM_N |
|---|---:|
| 25 Ω | 0,311 V |
| 100 Ω | 0,674 V |
| 1 MΩ | 0,943 V |

Le [journal](armnH147.log) et les [36 résultats](Horloge.csv) concordent avec la réponse RC à moins de 0,004 mV. La [fiche du SN74HCS74, page 5](https://www.ti.com/lit/ds/symlink/sn74hcs74.pdf) publie les seuils de commutation à 2, 4,5 et 6 V. Aucune interpolation ne constitue une garantie à 3,3 V. Le modèle ne comprend ni extraction du routage, ni inductances de retour, ni modèles des portes. Conserver le risque F3 ouvert et mesurer les deux commandes sur prototype après raccordement de GPIO12 et CLK2.

## Historique H146 · Commande PWROK

| Indicateur | H145 | H146 |
|---|---:|---:|
| Connexions manquantes | 6 | 5 |
| Réseaux incomplets sur 99 | 6 | 5 |
| Vias traversants | 310 | 314 |
| Pistes cumulées en mm | 2 316,71 | 2 345,40 |
| Masse In1 en mm² | 859,92 | 858,39 |
| Cuivre V33 en mm² | 407,79 | 405,41 |

[ERC](erc.rpt) vierge. [DRC et parité](drc.rpt) sans violation géométrique ni écart de schéma. Les [cinq ouvertures](Ouverts.csv) sont ARM_N, CHGLED, CLK2, GPIO12 et VRTC. Les 166 implantations, la nomenclature de 50 codes pour 135 pièces, les onze voies vidéo et les [jeux mécaniques](Jeux.csv) restent identiques. La coque de 105,5 × 30 × 17 mm dépasse la cible. La [masse haute](Masse.csv) dépasse 50 g de 5,554 g.

## Choix du tracé

Le [contrôle de connectivité](Liaisons.csv) vérifie séparément PWROK, V33_EN et EN_SENSE. Le premier trajet sur grille exigeait six vias. Un contournement du trou de positionnement et de la patte de blindage de J1 permet de conserver quatre vias sur PWROK. La retouche de V33 sur In2 ajoute 0,293 mm à V33. Le dernier déplacement du via en bord de carte augmente de 0,294 à 0,320 mm le jeu minimal entre pistes PWROK et CLR2_N. Sur les 14 [voisins étudiés](Voisinage.csv), aucune piste ne longe PWROK à 0,30 mm ou moins. Ce contrôle exclut les pastilles et les vias.

Les [33,357 mm de PWROK](Evolution.csv) incluent la dérivation vers TP28. Les 1,402 mm de projection F.Cu hors masse se situent dans les dégagements de ses quatre vias. Le [contrôle](retours.py) et le [validateur](valider.py) vérifient que la couverture des autres axes ne régresse pas. Le [test à 0,30 mm](Plans.csv) conserve 69 vias sur 69 pour GND et 21 sur 27 pour V33. À 0,18 mm, V33 conserve 25 sur 27. Le passage expérimental de ARM38 sur In1 reste à qualifier.

## Simulation ciblée de la commande et de la surveillance

Le banc H50 utilisait une résistance de 330 kΩ à la masse. Sur la carte actuelle, R89 de 10 kΩ alimente EN, puis R85 de 280 kΩ et R56 de 150 kΩ donnent SENSE. À courant de fuite nul, SENSE = EN × 150 / 430. Le [TPS63802, page 6](https://www.ti.com/lit/ds/symlink/tps63802.pdf) spécifie une entrée haute à 1,2 V, basse à 0,4 V et un seuil descendant pouvant atteindre 1,03 V. Pour le [TPS3808G01, sections 6.5 et 7.3.1](https://www.ti.com/lit/ds/symlink/tps3808.pdf), on prend 0,405 V avec ±2 % et 3 % d’hystérésis maximale. Les seuils de comparaison utilisés sont 0,3969 V à la descente et 0,425493 V à la montée.

Les deux bancs font varier la source entre 1,8 et 3,3 V, son impédance entre 100 Ω et 100 kΩ et la capacité supposée de PWROK entre 5 et 25 pF. Les deux combinaisons de tolérances opposent R89 et R85 à R56 à ±1 %, avec une fuite SENSE de ±25 nA. EN porte 15 pF et SENSE 5 pF. Ces hypothèses explorent la sensibilité du pont. Elles ne décrivent ni le comportement garanti de l’AXP2101 ni les capacités extraites du PCB. La résistance de sortie à l’état bas est supposée identique à celle à l’état haut dans le premier banc.

| À partir de 51 µs | [Coupure pilotée](PWROK.csv) | [Haute impédance](Flottant.csv) |
|---|---:|---:|
| Cas LTspice | 16 | 16 |
| Franchissement descendant EN à 1,03 V | 0,132 à 3,245 µs | 2,957 à 20,208 µs |
| Franchissement descendant SENSE à 0,3969 V | 0,403 à 3,505 µs | 2,399 à 19,271 µs |
| Instant SENSE moins instant EN | +69 à +523 ns | −1 597 à −211 ns |

À 50 µs, les plus petites marges hautes sont +233 mV sur EN et +65,5 mV sur SENSE. Le [calcul continu](pwrok.py) retrouve les mesures hautes à 0,0011 mV près. Les tensions légèrement négatives en fin de décharge résultent de la source de fuite constante du modèle. La comparaison porte sur les tensions des entrées. Elle exclut les délais internes, le démarrage de U56 alimenté depuis V33, les diodes de protection et la décharge de V33. Elle ne prouve donc pas l’ordre réel des sorties PG et RESET. Suivre le [protocole sur carte](exigences.md) avant de fermer le risque F7.

Bancs et journaux LTspice pour [coupure pilotée](pwrokH146.cir), [mesures pilotées](pwrokH146.log), [sortie flottante](flottantH146.cir) et [mesures flottantes](flottantH146.log).

## Historique H145 · Accès au test de la LED de charge

| Indicateur | H144 | H145 |
|---|---:|---:|
| Connexions manquantes | 7 | 6 |
| Réseaux incomplets sur 99 | 6 | 6 |
| Vias traversants | 309 | 310 |
| Pistes cumulées en mm | 2 312,88 | 2 316,71 |
| Masse In1 en mm² | 860,31 | 859,92 |
| Cuivre V33 en mm² | 408,20 | 407,79 |

[ERC](erc.rpt) vierge, [DRC et parité](drc.rpt) sans anomalie géométrique ni écart de schéma. Les [six ouvertures](Ouverts.csv) sont ARM_N, CHGLED, CLK2, GPIO12, PWROK et VRTC. Les [trajets estimés](Obstacles.csv) croisent tous du cuivre existant. Les 50 codes JLCPCB pour 135 pièces et les onze voies vidéo restent inchangés. [Masse](Masse.csv) estimée jusqu’à 55,554 g, soit 5,554 g au-dessus du plafond. La coque étudiée de 105,5 × 30 × 17 mm reste hors cible.

## Du schéma au test de charge

Suivre VRTC, R23 de 1,5 kΩ, LED_A, D9 puis CHGLED. La [lecture de connectivité KiCad](Liaisons.csv) trouve D9.1 et TP21 ensemble, U1.1 seule. Le déplacement de TP21 du dos du PMIC vers le dos de la carte près de D9 supprime une traversée de VBUS sur le trajet envisagé vers le point de test. La nouvelle branche mesure 3,599 mm, avec un via dont le [jeu anneau–CMS](Percages.csv) atteint 0,113 mm. Le via GND de C153 a été déplacé de 0,55 mm. Sur les 166 implantations, seule TP21 change. Les repères de TP21 et R23 ont été repositionnés.

Le [plan de masse](Plans.csv) conserve une région continue et 69 vias sur 69 à 0,30 mm. V33 conserve 21 sur 27 à 0,30 mm et 25 sur 27 à 0,18 mm. Le [contrôle de référence](retours.py) compare les axes F.Cu au témoin H143 puis le validateur compare chaque longueur à H144. Aucun axe préexistant ne perd davantage de couverture. Les 0,3505 mm hors plan de CHGLED se trouvent exclusivement dans le dégagement de son propre via. La piste expérimentale ARM38 de H144 sur In1 reste identique et demande toujours qualification.

## Accès aux 30 points de test

La première position essayée tombait sous la nappe. Une deuxième réduisait le jeu à 0,05 mm près de l’appui 25.001. La position retenue de TP21 sur B.Cu est X = 77,600 mm et Y = 67,575 mm dans KiCad. Le [calcul sur enveloppes H121](Jeux.csv) donne 0,550 mm à l’appui et 0,758 mm au coude de nappe le plus proche de TP21.

Le [contrôle d’accès](acces.py) projette une sonde perpendiculaire de rayon 0,50 mm avec 0,15 mm de décentrage hypothétique. La [marge latérale](AccesTP.csv) est positive sur 23 points côté dos et 7 points côté face. Le minimum est de 0,3375 mm à TP27 près de U301. TP21 garde 0,455 mm près de R23. Le calcul utilise les enveloppes physiques du blindage et de l’antenne de U4, la boîte KiCad incluant une zone de réserve bien plus grande que le corps du module. Ce test ne garantit ni le contact électrique sur la pastille, ni le passage du porte-pointe, ni l’accès à travers la coque fermée. Prévoir un test avant insertion des accessoires. Confirmer sur le gabarit et les pièces de série.

## Exécution des contrôles

Essais locaux sous Linux. Les contrôles Python de géométrie requièrent les fichiers de référence et les bibliothèques indiquées en fin de rapport. Isoler les contrôles KiCad avec pcbnew, Chrome et LTspice sous Wine. Le dépôt local pointe vers GitHub et ne contient pas de configuration GitLab CI. Aucun pipeline lancé, aucun droit d’administration ou rattachement de runner GitLab vérifié. Avant un premier pipeline GitLab, qualifier le projet, les droits et les machines disponibles pour chaque dépendance.

## Historique H144 · Raccordement de R112

| Indicateur | H143 | H144 |
|---|---:|---:|
| Connexions manquantes | 8 | 7 |
| Réseaux incomplets sur 99 | 7 | 6 |
| Vias traversants | 307 | 309 |
| Pistes cumulées en mm | 2 289,63 | 2 312,88 |
| Masse In1 en mm² | 867,01 | 860,31 |
| Cuivre V33 en mm² | 408,95 | 408,20 |

[ERC](erc.rpt) vierge, [DRC et parité](drc.rpt) sans violation géométrique ni écart de schéma. Les [connexions restantes](Ouverts.csv) sont CHGLED deux fois, ARM_N, CLK2, GPIO12, PWROK et VRTC. Les [sept passages théoriques](Obstacles.csv) présentent des conflits.

Le [contrôle de connectivité KiCad](Liaisons.csv) confirme R112.1, R163.1, U4.31, U111.6 et U601.12. ARM38 passe à 70,276 mm cumulés et quatre vias. Les 166 implantations, les 50 codes pour 135 pièces, les onze voies vidéo et les jeux sont conservés. [Masse](Masse.csv) haute estimée à 55,554 g pour une limite de 50 g. Coque étudiée de 105,5 × 30 × 17 mm toujours hors enveloppe. Aucun changement de contour, de connecteur ou de caméra.

## Compromis de masse et de retour du courant

La liaison utilise 18,694 mm en bord périphérique de In1. Le [remplissage](Plans.csv) de masse reste d’un seul tenant et 69 vias sur 69 restent proches du cuivre principal au test de largeur 0,30 mm. V33 conserve 21 sur 27 à cette largeur et 25 sur 27 à 0,18 mm. Ce passage occupe une partie de la référence de masse. Conserver cette copie pour comparaison avant décision sur le placement.

Le [contrôle géométrique](retours.py) soustrait le remplissage réel GND de la projection des axes de pistes F.Cu. Sur le premier trajet sans erreur, ADC_A perdait 2,791 mm de référence supplémentaire et AL2 1,333 mm. Décaler R19 et R20 a créé des conflits de masque et de placement. Ces déplacements ont été annulés. Le détour local de ADC_A près du via DP et le passage plus tardif près du via V33 donnent les [écarts finaux](Retours.csv) de +1,010 mm pour ADC_A, +1,183 mm pour AL2 et +0,701 mm pour ARM38. Aucune augmentation sur les autres axes. Ce contrôle exclut les pastilles, le champ autour des pistes et les chemins de retour réels. Mesurer le bruit pendant la commutation de ARM38. Rechercher un placement qui libère In1 avant validation.

## R112 et charge de C112

Le [banc H144](armH144.cir) complète le test H143 avec 47 kΩ, 4,7 nF et R113 de 4,7 kΩ ouverte côté CLK2. Le [journal](armH144.log) et les [24 résultats](Branche.csv) donnent un maximum de 0,935020 V sur ARM38 contre 0,935729 V auparavant. À 85 ns le maximum vaut 0,127426 V. Sur les 200 premières ns, ARM_RC atteint au plus 0,127398 **mV**. Le [calcul matriciel](branche.py) retrouve le pic ARM38 et la valeur à 85 ns à 0,00019 mV près. Le faible effet de R112 sur le pic initial laisse le risque ouvert. Le test suppose un front USB isolé, des capacités hypothétiques et C112 déchargé. La constante R112 × C112 de 220,9 µs dépasse largement la fenêtre simulée. La séquence complète avec U601 reste à tester.

## Historique H143 · Rappel de ARM38

Monocarte H72 de 51,5 × 19,55 mm avec largeur locale de 20,45 mm, quatre couches, épaisseur 1 mm. Schéma et nomenclature inchangés. Les 166 repères incluent 30 points de test. Les 50 codes JLCPCB couvrent 135 pièces, soit 16 références et 51 pièces de plus que P1E à périmètre codé égal. Stock à reconfirmer.

| Indicateur | H142 | H143 |
|---|---:|---:|
| Connexions manquantes | 9 | 8 |
| Réseaux incomplets sur 99 | 7 | 7 |
| Vias traversants | 306 | 307 |
| Pistes cumulées en mm | 2 278,28 | 2 289,63 |
| Cuivre V33 en mm² | 409,71 | 408,95 |

[ERC](erc.rpt) sans erreur ni avertissement. [DRC et parité](drc.rpt) sans violation géométrique ni écart de schéma. Les [8 ouvertures](Ouverts.csv) concernent CHGLED deux fois, ARM38, ARM_N, CLK2, GPIO12, PWROK et VRTC une fois chacun. Le [diagnostic de passage](Obstacles.csv) élargi trouve huit trajets théoriques, tous en conflit. Pour R112, reprendre ensemble ESP_EN, RUN et V33 avant de figer CLK2.

## Routage et marges H143

Le [contrôle de continuité](Liaisons.csv) relie U4.31, U111.6, U601.12 et R163.1. R163 rappelle ARM38 à la masse par 4,7 kΩ. R112 de 47 kΩ vers ARM_RC attend sa liaison. La [longueur cumulée](Evolution.csv) de ARM38 passe de 36,413 à 47,011 mm avec un via supplémentaire. C301 et R151 ont été décalés vers la gauche de 0,120 et 0,1125 mm. La distance entre C301 et la pastille V33 de U301 diminue de 1,098 à 1,064 mm.

Une première variante empiétait de 0,020 mm sur l’enveloppe de R151 malgré un DRC géométrique vierge. Après reprise de REQ_IO et ESP_EN, le [jeu anneau–CMS](Percages.csv) atteint 0,02689 mm près de R151. Le minimum global de 0,02535 mm près de U301 reste à examiner avec le fabricant. Le [test de largeur](Plans.csv) à 0,30 mm retrouve 21 vias sur 27 proches du cuivre principal V33 et 69 sur 69 pour GND. À 0,18 mm, V33 atteint 25 sur 27. Ces tests géométriques ne qualifient ni la chute de tension ni la tenue thermique.

Les [onze voies vidéo](Video.csv) restent inchangées. MCLK_ESP passe à 27,305 mm, SDA à 50,814 mm et EN_CORE à 72,779 mm. Le décalage local de USB_DM de 0,15 mm porte sa longueur à 37,104 mm contre 48,110 mm pour USB_DP. Vérifier la paire et les retours de courant avant qualification USB. Les [jeux simplifiés](Jeux.csv) restent inchangés, dont 0,55 mm à J2 et J3, 0,613 mm à la nappe et 1,011 mm entre antenne et R22. Ils ne valident pas la manipulation sans voir. La coque étudiée dépasse la cible de 5,5 × 1 × 1 mm et le [scénario de masse haut](Masse.csv) dépasse 50 g de 5,554 g.

## Sensibilité de ARM38 au couplage USB

Le [voisinage](Voisinage.csv) donne 5,230 mm à moins de 0,30 mm de USB_DM, avec un jeu minimal de 0,17 mm. Le [banc LTspice](armH143.cir) applique un front isolé de 0 à 3,3 V en 0,5 ou 5 ns. GPIO38 est en haute impédance, R112 déconnectée. Les capacités mutuelles de 0,1 à 2 pF et charges de 5 à 20 pF sont hypothétiques.

Sur [24 cas](TransitoiresARM.csv), le pic maximal atteint 0,935729 V pour 2 pF de couplage, 5 pF de charge et 0,5 ns de montée. Le maximum à 85 ns vaut 0,137738 V sur un autre cas. Le [calcul RC](arm.py) retrouve le [journal LTspice](armH143.log) à 0,000175 mV près. Cet accord vérifie le calcul. Il manque les capacités extraites, les modèles des entrées, les trains de données réels et la branche ARM_RC. Reprendre le test une fois R112 raccordée et vérifier les seuils et la chronologie de U601 avec CLK2.

## Historique H142 · Routage de CLR2_N

La [vérification du cuivre](Liaisons.csv) confirme une liaison de 31,883 mm entre la sortie U110.4 et l’entrée U601.13. Le premier essai utilisait huit vias et présentait trois défauts de dégagement. La reprise de PG_MR permet de passer entre PG_MR et ESP_EN au dos de la carte. Six vias suffisent. La première variante à six vias réduisait de 21 à 11 le nombre de vias V33 proches du cuivre principal au test de largeur de 0,30 mm. La correction près de IO45 et SCK restaure 21 sur 27. In1 conserve 69 vias sur 69 à ce même critère.

Le [contrôle de continuité](liaison.py) couvre aussi les cinq contacts de PG_MR et les quatre contacts de chacune des lignes du bus AXP. SCK conserve 28,323 mm, SDA passe de 51,138 à 51,055 mm. Recontrôler le bus avec les rappels de 2,2 kΩ et vérifier le démarrage de la carte vierge après déplacement des vias de BOOT et IO45.

## Risque de reset parasite

Le [relevé des écarts entre pistes](Voisinage.csv) indique 2,721 mm à moins de 0,30 mm de PG_MR et 4,972 mm près de ESP_EN. Les jeux minimaux respectifs sont de 0,259 et 0,224 mm. Le premier réseau est rappelé par R11 de 100 kΩ vers V33 quand les sorties de U3 et U56 sont libérées.

Le [banc LTspice](clrH142.cir) applique un front descendant de 3,3 V sur CLR2_N en 0,5 ou 5 ns. Il explore quatre capacités de couplage de 0,1 à 2 pF et trois charges de 5 à 20 pF. Dans les [24 cas](TransitoiresMR.csv), le minimum le plus bas atteint 2,35748 V avec 2 pF de couplage, 5 pF de charge et un front de 0,5 ns. La tension remonte à 3,07332 V à 1 µs. Avec 0,1 pF de couplage et les mêmes charge et front, le minimum vaut 3,23533 V. L’écart maximal du [contrôle analytique RC](clr.py) avec le [journal](clrH142.log) vaut 0,000119 mV.

Ces capacités sont hypothétiques. Le banc ne représente ni les composants internes de U81, ni les protections, ni les effets distribués ou le couplage vers ESP_EN. Il ne garantit aucune immunité. Mesurer simultanément TP24, TP4 et CLR2_N sur prototype. Comparer les creux et durées aux seuils des récepteurs et reprendre le routage si nécessaire.

## Historique H141 · Autorisation de l’horloge caméra

Le [parcours du cuivre KiCad](Liaisons.csv) confirme que la sortie U601.5 rejoint TP25.1, R40.1, U110.6 et U161.2. La porte ET U161 doit laisser passer MCLK_ESP sur DRV quand RUN est haut et DOVDD établi. La résistance R40 de 1 kΩ relie RUN à GATE_PWDN. Mesurer la coupure de l’horloge et la commande de veille simultanément.

Les [trajets depuis U601.5](TrajetsRUN.csv) partagent une partie de leurs pistes. Le réseau cumule 86,524 mm et neuf vias. La branche vers U161.2 mesure 36,073 mm avec quatre vias. Celle vers U110.6 atteint 70,133 mm avec huit vias. En reprenant la vitesse hypothétique de 0,15 mm/ps et 1 mm équivalent par via, les temps de vol valent 267 et 521 ps. Ce modèle géométrique exclut les réflexions, les délais de porte et les charges. Vérifier les fronts au récepteur et les impulsions tronquées en cas d’arrêt asynchrone.

Le nouveau tronçon passe entre les vias A_HREF et A_VSYNC. Le via A_VSYNC se déplace de 0,05 mm sur chaque axe. [VSYNC](Video.csv) gagne 0,059 mm avant le traducteur. Le décalage estimé face à PCLK passe de +58,2 à +58,6 ps. Les dix autres lignes restent identiques. Les [proximités sur même couche](Voisinage.csv) atteignent 0,17 mm avec DOVDD et DVDD, hors vias et pastilles. Le routage conserve In1 pour la masse et ajoute un via de masse près de U161.

Le détour de AL2 ajoute 0,166 mm. Le calcul à 100 mA et 70 °C donne un biais de 1,416 mV pour le double de la mesure ADC_A au regard de U152.1. Les [tensions du scénario chargé](Charge.csv) restent identiques à la précision du rapport. Les journaux LTspice de H141 restent les témoins des scénarios précédents. Les essais de séquence et de perte de DOVDD restent ouverts dans l’[AMDEC](AMDEC.csv).

## Historique H140 · Rappel de GPIO12

Le [parcours des pistes et vias dans KiCad](liaison.py) vérifie séparément les deux groupes de pastilles. Le [résultat](Liaisons.csv) montre que U4.20 et R110.2 communiquent par 21,234 mm de cuivre de 0,13 mm et deux vias. R110.1 rejoint DOVDD. Le rappel de 4,7 kΩ ne fixe donc plus le niveau lorsque ce rail est coupé. U110.3 reste isolée. Vérifier l’état de cette entrée avant configuration du WROOM et en défaut après raccordement.

Le trajet passe au dos entre les circuits de commande et le bord de carte. Il préserve le pont V33, In1 sans piste de signal, les [onze voies vidéo](Video.csv) et les [jeux nominaux](Jeux.csv). Le test de largeur de 0,30 mm retrouve 68 vias sur 68 pour GND et 21 sur 27 pour V33. Le cuivre V33 gagne 1,30 mm². Les [mesures de voisinage](Voisinage.csv) relèvent 2,166 mm de GPIO12 à 0,30 mm ou moins de ADC_A, avec un jeu minimal de 0,17 mm. Relever les erreurs de conversion pendant les fronts. Les scénarios LTspice hérités ne modélisent pas cette perturbation.

## Implantation locale et découplage

Sept [empreintes](Implantation.csv) changent de position. C301 et R151 passent à la verticale. R163, U301, R19, R27 et TP14 sont décalés. Les 159 autres restent en place. Actualiser le gabarit pour TP14, déplacé de 0,35 mm. Contrôler le montage de ces passifs et les tolérances du masque avant lancement.

La distance entre centres de pastilles V33 de U301 et C301 passe de 1,389 à 1,098 mm, sur la même face. Le premier trajet de masse de C301 faisait un détour par R163. La liaison directe vers le via de masse mesure maintenant 1,602 mm sur 0,18 mm de largeur. Vérifier le découplage pendant la commutation des trois sorties. La continuité seule ne qualifie pas les transitoires.

## Historique H139 · Veille et séquence de démarrage

La piste GPIO13 de 0,13 mm relie U4.21 à Q2.2 sur 29,509 mm via In2 et deux vias traversants. La grille de Q2 reste sur GATE_PWDN et le drain sur PWDN avec R39 reliée à DOVDD. Le [contrôle](commandes.py) recoupe les bornes du schéma et le DRC. Il faut encore qualifier les niveaux réels à J2.17.

La première tentative empiétait sur le rectangle de contrôle de TP5 de 0,023 mm. La suivante ramenait de 21 à 20 le nombre de vias V33 proches du cuivre principal après érosion au critère de 0,30 mm. Le passage final restaure 21 sur 27. La masse conserve 68 sur 68. Ces indicateurs géométriques ne garantissent pas la tenue en courant. Voir les [perçages](Percages.csv) et les [plans](Plans.csv).

Le [contrôle de proximité](Voisinage.csv) relève un jeu minimal de 0,17 mm avec EN_CORE et de 0,22 mm avec ESP_EN. Sur GPIO13, 19,266 mm passent à 0,30 mm ou moins de EN_CORE. Contrôler à l’oscilloscope les transitions et toute impulsion de validation ou de reset avant capture. Les bancs LTspice antérieurs restent des scénarios de référence. Ils ne modélisent pas le couplage extrait de ce nouveau trajet.

SDA de l’AXP mesure désormais 51,138 mm. EN_CORE mesure 72,209 mm. Les [onze voies DVP](Video.csv) restent continues.

## Historique H138 · SCCB et distribution électrique

La [vérification du câblage](commandes.py) recoupe les bornes du schéma, les valeurs des résistances et les connexions ouvertes du DRC. Les deux rappels de 1,5 kΩ sont reliés au DOVDD commuté. Les 166 empreintes restent en place. Le circuit conserve les protections, les onze voies vidéo et les jeux nominaux de H137.

| Signal | Trajet et rappel | Cuivre cumulé | Vias |
|---|---|---:|---:|
| Horloge SIO_C | U4.23, J2.20, R24.1 | 28,854 mm | 3 |
| Données SIO_D | U4.22, J2.22, R25.1 | 28,469 mm | 4 |

La première version électriquement continue déplaçait R6 vers SW3. Elle ne laissait que 0,05 mm entre leurs enveloppes et faisait chevaucher le via V33 avec une pastille. Le trajet retenu conserve le jeu de 0,30 mm. Il faut mesurer la sensibilité de TS aux fronts de RESETB. Leur écart minimal entre pistes atteint 0,1615 mm sur un parcours dont 1,993 mm se situe à 0,30 mm ou moins. SIO_C garde 0,52 mm face à SIO_D.

Un premier passage réduisait de 21 à 14 le nombre de vias V33 proches de la région principale au test de largeur de 0,30 mm. La reprise de SIO_C, RESETB et du via BAT rétablit 21 sur 27. Le contrôle par érosion ne qualifie ni les pointes de courant ni la chute réelle. La somme des résistances des segments BAT à 70 °C passe de 89,79 à 89,57 mΩ. La piste SDA de l’AXP passe de 50,262 à 51,179 mm. Recontrôler le bus et la mesure de température sur prototype.

### Essai LTspice de libération des deux lignes

Le [calcul nodal](sccb.py) superpose les charges sur le cuivre de la copie. Le [scénario de 200 mA](Charge.csv) répartit 160 mA à J2, 10 mA par traducteur et 2 mA à chacun de cinq autres points. Ce sont des hypothèses de charge fixes. À 70 °C avec 2,8 V en amont et 200 mΩ dans U151, le calcul donne 2,703 V à J2.14 et 2,715 V aux rappels R24 et R25. Les capacités et le courant dynamique des composants ne sont pas extraits.

Le [banc LTspice](sccbH138.cir) utilise ces tensions, un rappel de 1 515 Ω, une sortie de 80 Ω à l’état bas et un courant de fuite de 1 ou 20 µA. Il compare une entrée sans rappel interne actif à un tirage parasite de 45 kΩ à la masse. Les [24 résultats](SCCB.csv) couvrent les deux lignes, 35, 75 et 120 pF et deux instants de lecture après libération. L’écart maximal au calcul RC est de 0,158 mV. Voir le [journal](sccbH138.log).

Le seuil de tri WROOM de H91 est de 0,75 × 3,465 V, soit 2,59875 V. La fenêtre de 400 ns provient de la différence entre 1,3 µs de phase basse et un retard hypothétique de 0,9 µs. Elle permet de tester une lecture pénalisante sur SIO_D. Le même seuil sur SIO_C sert uniquement de comparaison.

| Charge et défaut simulé, fuite de 20 µA | Marge SIO_D à 400 ns | Marge après 1,989 µs |
|---|---:|---:|
| 35 pF | +85,04 mV | +86,39 mV |
| 75 pF | +10,86 mV | +86,39 mV |
| 120 pF | -196,30 mV | +86,35 mV |
| 75 pF avec 45 kΩ vers la masse | -65,86 mV | -1,06 mV |

Commencer à 100 kHz, viser au plus 75 pF avec la nappe et désactiver les tirages internes sur GPIO14 et GPIO21 en drain ouvert. Mesurer les temps réels de libération et de lecture ainsi que les niveaux aux deux extrémités. Le cas avec 45 kΩ et 20 µA reste sous le seuil même après stabilisation. Ralentir seul ne résout pas ce défaut. Vérifier également l’absence de réalimentation à DOVDD coupé. Ces essais ne qualifient pas le fonctionnement à 400 kHz.

## Historique H137 · Trajet jusqu’à Q2

La dérivation part du via proche de J3. PWDN totalise 67,102 mm et sept vias, dont cinq nouveaux. Le trajet sur In2 passe entre les pistes du bus AXP et le réseau logique nommé Q2. Ce réseau est distinct du transistor de repère Q2. Les premières variantes coupaient BAT et SCK ou rapprochaient trop un via GND de C56.2. La version retenue conserve BAT et restaure le via initial de C56 avec 0,065 mm entre l’anneau et l’enveloppe de la pastille.

La piste SDA passe de 48,043 à 50,262 mm et TS de 32,752 à 32,839 mm. CC1 et CC2 restent continus après reprise locale. Les [plans](Plans.csv) indiquent une perte de 30,98 mm² de V33. Vérifier la tension sous rafales avant de valider ce compromis. Le test de largeur de 0,18 mm garde 25 vias sur 27 proches de la région principale. Les onze voies DVP, les résultats du calcul à J2 et les jeux simplifiés sont inchangés.

### Vérification LTspice du couplage vers PWDN

Le [contrôle de proximité](Voisinage.csv) relève 10,907 mm de PWDN à 0,30 mm ou moins de SDA et 3,659 mm à proximité de MCLK_ESP. L’écart minimal à SDA vaut 0,1528 mm. Le [banc LTspice](pwdnH137.cir) représente Q2 bloqué par un circuit ouvert et R39 par 1,5 kΩ sous 2,8 V. L’horloge 24 MHz a des fronts de 2 ns. Une descente de SDA de 3,3 V à zéro en 10 ns commence à 500 ou 520 ns. Les [24 cas](Veille.csv) associent 5 ou 20 pF de charge, 0,2 à 2 pF de couplage avec SDA et 0,1 ou 0,5 pF avec MCLK_ESP.

* L’horloge seule donne un minimum de 2,563 V. Le cas 6 combiné descend à 2,131 V, soit 171 mV au-dessus du repère exploratoire de 70 % de DOVDD. La tension maximale observée atteint 3,037 V, soit 237 mV au-dessus du rail nominal.
* Le [calcul par intervalles](pwdn.py) contrôle les trois mesures du [journal](pwdnH137.log) à chaque cas. L’écart maximal vaut 0,003 mV. Cela vérifie le modèle linéaire.
* Les capacités sont hypothétiques. La nappe, les protections internes, les fuites, les fronts du réseau logique Q2 et les rails en transition restent à caractériser. Confirmer les seuils et limites absolues du module, mesurer les injections et vérifier la montée du bus AXP après les changements de SDA. Aucune marge garantie au capteur ne peut être déduite de ce seul essai.

## Tronçon de J2 à R39 conservé depuis H136

En H136, la première tentative plaçait un via RESETB sur la patte M2 de J3. Le via déplacé laisse 0,150 mm entre son anneau et l’enveloppe de M2. Le nouveau via PWDN à proximité garde 0,250 mm. Vérifier les tolérances du masque avant fabrication. Les 166 empreintes gardent leur position et les jeux mécaniques simplifiés restent inchangés.

Le tronçon de 8,661 mm passe sur les deux faces avec deux vias. R39 de 1,5 kΩ relie PWDN à DOVDD. La [vérification](commandes.py) recoupe les trois pastilles de PWDN et le câblage de la grille et de la source de Q2 avec le schéma exporté.

Les onze voies DVP restent identiques. La reprise de H136 fait passer MCLK_ESP de 26,881 à 26,932 mm. À 70 °C et 100 mA de charge isolée, la perte calculée sur DVDD passe de 20,016 à 20,292 mV. L’écart de 0,276 mV ne couvre ni les tolérances du régulateur ni la nappe. Vérifier la tension au capteur pendant la capture.

## Trajet de RESETB et risque de couplage

La [vérification électrique](commandes.py) recoupe les sept pastilles exportées avec le DRC. Q1.3, TP26, J2.19, R38.1 et les trois entrées OE de U95, U96 et U97 partagent 71,259 mm de pistes cumulées et 14 vias. H135 ajoute huit vias sans déplacer les composants. La longueur inclut les branches. R38 de 1,5 kΩ ramène le signal à DOVDD après libération par Q1.

Historique H135. Les premiers essais croisaient notamment USB_DP et VSYS. Le trajet retenu conserve ces pistes. Il impose de déplacer un via BAT, deux vias V33 et de reprendre SCK, TS et ESP_EN. BAT conserve 33,149 mm et deux vias avec une somme de résistances de 89,79 mΩ à 70 °C contre 89,86 mΩ. La piste TS passe de 31,573 à 32,752 mm. SCK du bus AXP passe de 27,728 à 28,323 mm. Le [contrôle de proximité](Voisinage.csv) relève un minimum de 0,1528 mm entre RESETB et SCK et 4,193 mm de RESETB à 0,30 mm ou moins de SCK sur la même couche.

### Essai LTspice ciblé

Le [banc](resetH135.cir) hérité de H135 libère RESETB à 0 V, avec une alimentation idéale de 2,8 V. À 500 ns, SCK descend de 3,3 V à zéro en 1 ou 10 ns. Les [24 cas](Reset.csv) combinent une charge de 5, 20 ou 50 pF et un couplage de 0,2 à 2 pF. Ces hypothèses explorent la sensibilité du circuit. Aucune capacité n’a été extraite de la carte. Le circuit équivalent exclut les modèles de broches, les protections et les effets distribués de la nappe.

* La montée de 30 à 70 % dure entre 6,61 et 66,09 ns. Le temps maximal pour atteindre 90 % vaut 179,60 ns.
* Le cas 4 atteint 1,901 V avec 5 pF de charge, 2 pF de couplage et un front de 1 ns. Il passe 59 mV sous le repère de 70 % de DOVDD. Ce repère est une hypothèse de calcul. Comparer les niveaux aux seuils garantis et aux temps de transition admissibles des quatre entrées avant toute acceptation.
* Le premier essai sans point de fonctionnement injectait une charge initiale artificielle. Le [journal retenu](resetH135.log) utilise un point initial avec RESETB à zéro et SCK déjà haut. Le [contrôle analytique](reset.py) recalcule les instants de franchissement et le creux. Les écarts restent sous 50 ps et 0,001 mV. L’accord valide le calcul RC uniquement.

Mesurer sur TP26, J2 et chaque OE avec des sondes de faible capacité pendant les transactions AXP, au reset et en veille. Rechercher un trajet plus court et réduire la proximité avec SCK. Vérifier également l'intégrité de la mesure de température TS et les transitoires sur le plan V33.

## Commandes d’alimentation conservées

EN_IO relie U301.3 à U151.3 sur 31,087 mm avec deux vias. En H134, R27 a été déplacée de 0,10 mm en Y KiCad pour dégager le via VSYNC. Le jeu minimal entre pistes atteint 0,1528 mm face à EN_A sur un parcours dont 0,816 mm se situe à moins de 0,30 mm. Face à VSYNC et RUN, le minimum vaut 0,270 mm. Vérifier les fronts réels et les courants de retour pendant les transitions.

### Pont 3,3 V à contrôler

La première tentative en H134 isolait C113. Sur cette copie, une piste B.Cu de 0,18 mm relie les vias en (84,00 mm, 82,00 mm) et (85,45 mm, 82,75 mm). Les deux régions d’In2 communiquent par ce chemin. Le [calcul série](pont.py) couvre les 2,412 mm de piste et deux fûts de 1 mm, diamètre 0,20 mm et métallisation supposée de 20 µm. À 70 °C et sous 200 mA hypothétiques, la chute vaut 2,24 mV pour 35 µm de cuivre et 2,87 mV pour 25 µm. Les [douze cas](Pont.csv) excluent les plans, les transitoires et les tolérances des perçages. Mesurer la chute et l’ondulation à C113 et aux traducteurs en capture simultanée avec la radio. Rechercher un chemin In2 continu lors de la reprise du secteur.

### Couplage EN_A et EN_CORE étudié en H133

EN_A se trouve à 0,30 mm ou moins de la piste EN_CORE sur 11,521 mm. Leur écart minimal atteint 0,1528 mm. Le [banc LTspice](couplageH133.cir) évalue une transition de 0 à 3,3 V imposée sur une ligne voisine. L’autre ligne est ramenée à zéro par une résistance. Deux rampes de 0,5 et 2 ns, quatre capacités mutuelles de 0,2 à 2 pF et deux charges de 5 et 20 pF donnent les [48 cas](Couplage.csv) résumés ci-dessous.

| Rappel équivalent à zéro | Pic le plus élevé | Maximum 10 ns après la fin du front |
|---|---:|---:|
| 25 Ω | 0,311 V | < 0,001 V |
| 100 Ω | 0,674 V | 0,00285 V |
| 10 MΩ, défaut de commande simulé | 0,943 V | 0,94272 V |

Le [contrôle Python](couplage.py) confronte le [journal LTspice](couplageH133.log) à la solution analytique du même réseau RC. L’écart maximal est inférieur à 0,001 mV. Cela vérifie le calcul. Les capacités et résistances restent hypothétiques. Il manque le modèle des sorties, les protections internes, les paramètres extraits du circuit et les seuils garantis. La durée du pic et le comportement du récepteur doivent être vérifiés avant de décider si une séparation supplémentaire est nécessaire.

## Vidéo à contrôler après déplacement des vias

| Piste en sortie des traducteurs | H137 | H138 | Variation |
|---|---:|---:|---:|
| PCLK | 3,651 mm | 3,651 mm | 0 mm |
| HREF | 9,243 mm | 9,243 mm | 0 mm |
| VSYNC | 9,979 mm | 9,979 mm | 0 mm |

Ces trois pistes conservent chacune deux vias. Les longueurs des huit lignes de données sont inchangées. Le [scénario de propagation](Video.csv) donne des écarts de −72,1 à +58,6 ps par rapport à PCLK, avec 1 mm équivalent par via et une vitesse supposée de 0,15 mm/ps. Ce calcul exclut les délais des TXU0104, le câblage flexible et les caractéristiques temporelles du récepteur.

## Commandes de la caméra

U4.34 rejoint U301.9 sur REQ_D. Quand ESP_EN et REQ_D sont tous deux hauts, la porte ET doit activer EN_CORE sur U301.8. Ce réseau dessert U153.3, U109.2, U601.1 et TP29. Il totalise 72,209 mm de pistes et cinq vias. Le trajet vers U153 emprunte In2 puis la face avant. La piste vers TP29 reste au dos. In1 conserve son rôle de plan de masse.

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
* En H134, le détour de USB_DP diminue de 0,117 mm et le via DM change de position. Seuls 0,758 mm des 48,110 mm de cuivre USB_DP sont à proximité de USB_DM sur la même couche. Ces longueurs cumulées incluent les branches. La continuité est établie, la paire reste à reprendre pour la qualité du signal.


## Quelle tension parvient à J2 ?

AL2 relie U1.19, C482.2, R36.1, TP23, C153.1 et U152.1. Son cuivre totalise 71,591 mm et huit vias. Il passe près de C20 et C35 puis franchit la piste TS en face avant. Un passage direct au dos aurait croisé TS. Le retour de masse sur In1 reste libre de pistes de signal.

Les [84 scénarios continus](Camera.csv) considèrent une seule charge à J2, de 0 à 200 mA, à 20 ou 70 °C cuivre. Les valeurs de 0, 100 et 200 mΩ servent à mesurer la sensibilité à la résistance du commutateur. Elles ne constituent pas une garantie du fabricant. À 100 mA et 70 °C avec 100 mΩ pour U151 et U152, chaque commutateur actif dissiperait 1 mW.

| Rail | Départ supposé | Perte amont avec pont | Commutateur | Piste aval | Tension à J2 |
|---|---:|---:|---:|---:|---:|
| AVDD, broche 21 | 2,8 V | 32,90 mV | 10 mV | 2,82 mV | 2,7543 V |
| DOVDD, broche 14 | 2,8 V | 19,73 mV | 10 mV | 9,54 mV | 2,7607 V |
| DVDD, broche 15 | 1,5 V en sortie U153 | hors calcul | sans objet | 20,29 mV | 1,4797 V |

Le [modèle nodal](dovdd.py) emploie les segments de KiCad, les enveloppes des pastilles équipotentielles, 35 µm de cuivre externe, 18 µm interne et des trous de 0,2 mm métallisés sur 20 µm. Les résultats par charge isolée sont disponibles pour [AL2](AL2.csv), [AL1](AL1.csv), [AVDD](AVDD.csv), [DOVDD](DOVDD.csv) et [DVDD](DVDD.csv). Le [calcul à J2](camera.py) vérifie les composants et les connexions des ponts avant de cumuler les pertes.

Les deux ponts de 10 kΩ + 10 kΩ sont modélisés avec un ADC idéal. À 100 mA et 70 °C, le double de la lecture [ADC_A](MesureAL2.csv) surestime U152.1 de 1,42 mV et celui de [ADC_IO](Mesure.csv) surestime U151.1 de 14,16 mV. Mesurer aussi en aval. La marge garantie au capteur reste inconnue. Il manque la dispersion des régulateurs et des ponts, la charge des traducteurs, les transitoires, le retour de masse, les contacts et la nappe. Le modèle de chute continue reste celui de H130.

## Conséquences du passage d’AL2

Historique du passage d’AL2. C35, R1 et R2 remontent de 0,25 mm et C20 de 0,05 mm sur le dessin KiCad. La [distance de C35 à VSYS](Proximite.csv) augmente de 0,005 mm. Le premier essai comportait notamment un conflit SCK et GND. Le déplacement du via et la reprise de SCK ont résolu ce conflit. SCK passe de 27,552 à 27,728 mm.

VBUS et VSYS passent chacun à 0,18 mm sur 0,121 mm au voisinage du via AL2. À 0,20 mm sur cette portion, KiCad ne trouvait que 0,1472 mm de jeu pour 0,150 mm requis. Les [résistances cumulées des branches](Puissance.csv) à 70 °C passent de 45,97 à 46,68 mΩ pour VBUS et de 124,40 à 126,37 mΩ pour VSYS. Ces sommes ne représentent pas une résistance point à point. Contrôler les pointes et l’échauffement au banc.

Le [plan de masse](Plans.csv) reste continu. À 0,18 mm, 25 vias V33 sur 27 restent proches de la région principale d’In2. Les deux autres dépendent du pont arrière. À 0,30 mm, le test donne 69 sur 69 pour GND et 21 sur 27 pour V33. Sur les [307 vias](Percages.csv), la distance minimale du bord du trou à une enveloppe CMS est de 0,125 mm près de U301.9, avec 0,025 mm côté anneau. Le via EN_IO près de U151.3 garde 0,050 mm côté anneau. Confirmer le masque et les tolérances de perçage.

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

Le [diagnostic de passage](Obstacles.csv) cherche un trajet par paire du DRC sur une grille de 50 µm, avec F, B et In2 codées 0, 1 et 2. Il donne des indices de conflit. Une recherche infructueuse ne démontre aucune impossibilité. Traiter en priorité GPIO12. Vérifier les marges de PWDN et RESETB avant tout essai de capture. Garder In1 pour la masse.
## Montage et limites

Une seule carte de 51,50 × 19,55 mm, largeur locale de 20,45 mm, quatre couches et épaisseur de 1 mm. Les 166 empreintes incluent 135 CMS avec 50 codes, R33 non monté et 30 TP. Sont conservés ESP32-S3-WROOM-1-N16R8, AXP2101 et trois TXU0104RUTR. Passifs normalisés de 0402 à 0805. Le stock et le préassemblage JLCPCB restent à confirmer. Face aux 84 pièces et 34 codes annoncés en P1E, le surcroît est de 51 pièces et 16 codes sur le périmètre codé. La réduction de BOM reste ouverte.

Les [166 repères](Reperes.csv) sont visibles dans KiCad. Le contrôle par enveloppes Fab relève 34 recouvrements possibles et 36 textes à plus de 4 mm de leur origine. Contrôler leur lecture après assemblage. Le plan hors ligne permet de retrouver chaque référence sur les deux faces.

Les [jeux](Jeux.csv) proviennent des enveloppes simplifiées de H121. La tentative de placement de R23 en face avant pénétrait un appui de 0,50 mm. Le jeu minimal entre la nappe et TP4 vaut 0,613 mm. Le corps de J2 garde 0,550 mm devant TP22 et le volume indicatif de J3 garde 0,550 mm devant R6. La distance entre la zone antenne et R22 vaut 1,011 mm. Le minimum général reste 0,30 mm. Le verrou ouvert de J2 conserve 1,635 mm et le guide de J3 0,767 mm. Vérifier l’orientation des contacts avant alimentation. La nappe H119 ne garde que 0,018 mm de longueur nominale et peut subir une interférence latérale de 0,03 mm. Essayer l’accès aux deux connecteurs depuis la même face, sans retourner la carte ni déposer la plaque.

La coque étudiée de 105,5 × 30 × 17 mm dépasse la cible de 5,5 × 1 × 1 mm hors pince. Le propriétaire n’a pas approuvé cet agrandissement. Vérifier la radio avec l’aluminium à 5,90 mm de l’antenne, les températures peau et cellule, l’étanchéité et la pince en vibration.

[Masse](Masse.csv) nominale héritée de 43,056 g. Avec le pack de 23 g, le scénario haut donne 51,044 g, soit une marge de −1,044 g. À 10 mg par pièce supplémentaire, il atteint 51,554 g. Avec un pack de 27 g, le scénario le plus lourd étudié atteint 55,554 g, soit 5,554 g de trop. À hypothèses mécaniques et PCBA inchangées dans ce scénario, le pack complet devrait peser au plus 21,445 g. La masse réelle du cuivre et des composants reste à mesurer. La cible de 50 g au pire cas n’est pas démontrée.

## Reproduire les vérifications

Dans une copie du dépôt avec H121, H124, H143 et H147 voisins, exécuter successivement les commandes suivantes avec KiCad 9 et Python équipé de pcbnew, NumPy, Pillow, SciPy et Shapely.

```bash
bash essayer.sh
ltspice -b busH128.cir && ltspice -b couplageH133.cir && ltspice -b resetH135.cir && ltspice -b pwdnH137.cir && ltspice -b sccbH138.cir && ltspice -b clrH142.cir && ltspice -b armH143.cir && ltspice -b armH144.cir && ltspice -b pwrokH146.cir && ltspice -b flottantH146.cir && ltspice -b armnH147.cir
bash verifier.sh
bash examiner.sh
python3 tester_plan.py
```

La première commande reconstruit le PCB à partir de H147 et remplit les plans. La deuxième relance LTspice sous Wine. La troisième contrôle le placement, les jeux, les plans et les 4 ouvertures attendues de cette révision. La quatrième requiert g++ C++20 et H124 pour le diagnostic. La dernière teste le plan dans Chrome. Dans l’archive autonome, utiliser seulement `bash check.sh` pour reproduire les contrôles KiCad.
