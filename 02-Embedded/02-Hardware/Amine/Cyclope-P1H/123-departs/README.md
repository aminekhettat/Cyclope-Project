# Cyclope GEN3 · H123 S · Revue de routage monocarte

**Ne pas fabriquer ni alimenter.** Le schéma et le placement sont complets sur la copie. Le routage reste interrompu sur 30 réseaux, notamment au démarrage et sur les commandes caméra.

[Projet KiCad](KiCad/Cyclope.kicad_pro) · [Schéma PDF, 11 pages](Schema.pdf) · [PCB](KiCad/Cyclope.kicad_pcb) · [Faces externes](Carte.svg) · [BOM](BOM.csv) · [Regroupement JLCPCB](Achats.csv) · [AMDEC](AMDEC.csv) · [Exigences](exigences.md)

## Choix de la copie S

| Mesure KiCad | H122 G | H123 S |
|---|---:|---:|
| Connexions ouvertes | 75 | 51 |
| Réseaux incomplets | 50 | 30 |
| Voies DVP continues des deux côtés des TXU | 3/11 | 11/11 |
| Vias traversants | 220 | 253 |
| Longueur cumulée de pistes en mm | 1 395,81 | 1 622,84 |

[Comparatif](Comparatif.csv) · [ERC](erc.rpt) · [DRC et parité](drc.rpt) · [Connexions à terminer](Ouverts.csv) · [Détail par réseau](Reseaux.csv)

ERC sans violation et aucun écart de parité. Le DRC relève séparément les 51 ouvertures et 119 avertissements de sérigraphie, dont 50 sur cuivre exposé et 69 superpositions. Aucun autre type signalé avec ces règles. T économise 12 vias mais ajoute cinq ouvertures et une piste pendante. S reste le témoin. Reprendre les détours et réduire les vias après fermeture. Les 166 repères sont visibles dans KiCad. Valider leur lisibilité puis placer BLIND SYSTEMS, Cyclope GEN3, la révision et, si possible, le logo blanc. Le SVG sert au repérage.

## Implantation et nomenclature

Contour H72 de 51,50 × 19,55 mm avec largeur locale de 20,45 mm, épaisseur 1 mm. Couches F.Cu, In1.Cu dédiée à la masse, In2.Cu mixte 3,3 V et signaux, B.Cu. Six positions reprises depuis H122 pour dégager les sorties de puissance et vidéo, U56, C56, TP24, R12, R13 et C26. [Positions](Implantation.csv) · [Contrôles](verification.txt) · [Découplage](Proximite.csv).

Aucun changement de schéma ni de BOM depuis H121. U4 ESP32-S3-WROOM-1-N16R8, U1 AXP2101 et U95 à U97 TXU0104RUTR implantés. Les résistances et condensateurs utilisent 0402, 0603 ou 0805. L’inductance a une empreinte dédiée DFE201610P. Au périmètre des pièces codées, 135 CMS sur 50 codes contre 84 sur 34 pour P1E, soit 51 pièces et 16 codes supplémentaires. Les 30 TP et R33 non montée sont exclus. Stock et préassemblage JLCPCB à reconfirmer.

## Ordre de reprise

1. **Démarrage.** Conserver VREF et VMID sans via, PWRON et TS continus. Raccorder ESP_EN, PWROK, RUN, VRTC et les commandes restantes. Tester carte vierge, appui long, bouton bloqué, veille et branchements USB répétés.
2. **Caméra.** Fermer DOVDD, EN_CORE, RESETB, PWDN et le bus de contrôle. SIO_C et SIO_D sont entièrement à tracer. Les deux parties de MCLK totalisent 47,498 mm et six vias. Raccourcir cette horloge. Les sorties D0 à D7 vers U4 mesurent 2,841 à 3,886 mm sans via. Le [calcul vidéo](Video.csv) estime −69,3 à +60,1 ps par rapport à PCLK en cumulant les deux côtés avec 1 mm par via et une permittivité effective de 4. Il exclut les délais TXU, la nappe, les fronts et les discontinuités. Vérifier les marges de configuration et maintien au récepteur.
3. **USB 5 V sans PD.** Les deux polarités, CC1 et CC2 sont reliées. USB_DP et USB_DM cumulent respectivement 44,132 et 36,088 mm de cuivre, branches comprises. Cette différence ne mesure pas le décalage temporel de la paire. Revoir le couplage et les retours, puis tester programmation, ESD, limitation, appel de courant et protection vers 6 V.
4. **Alimentations.** GND, V33, USB5, VBUS, BAT, VSYS, LX1, LX2 et AVDD continus. Les [plans](Plans.csv) forment chacun un polygone connecté. Au test géométrique de retrait de 0,15 mm par bord, seuls 25 des 27 vias V33 restent proches de la composante principale. Revoir les étranglements avant de qualifier le courant.

À tracé identique, élargir localement de 0,24 à 0,50 mm abaisse à 20 °C la somme des résistances de BAT de 110,12 à 74,62 mΩ et de VSYS de 124,86 à 100,39 mΩ. [Avant](essais/Avant.csv) · [Après](Puissance.csv). Hypothèses de cuivre externe 35 µm, interne 18 µm, paroi de via 20 µm et perçage 0,20 mm. La somme traite toutes les branches en série. Mesurer la chute sous charge réelle et valider l’empilage fabricant avant de fixer une marge électrique.

## Intégration et limite de 50 g

Les [jeux](Jeux.csv) proviennent des enveloppes simplifiées de la maquette Blender H121 reprojetées avec le placement S. J1, J2, J3, U4 et les trois boutons sont inchangés. Le minimum nominal atteint 0,30 mm près des appuis et boutons, 0,35 mm près de J1, 0,680 mm aux contacts de la nappe, 1,635 mm au verrou ouvert de J2 et 0,767 mm au guide J3. Vérifier l’insertion et le retrait sur la même face sans déposer le PCB ou la plaque.

La nappe H119 conserve seulement 0,018 mm de longueur disponible en borne courte avant tolérances de montage. Le jeu latéral centré de 0,035 mm par côté peut devenir une interférence totale de 0,03 mm. Confirmer le sens des contacts du FH12 et le brochage avant mise sous tension. La coque d’étude de 105,5 × 30 × 17 mm dépasse la cible de 5,5 × 1 × 1 mm hors pince. Agrandissement non approuvé. Réserve antenne sous paroi de 0,70 mm et aluminium à 5,90 mm selon H121. Tester RF sur tête et températures peau et cellule.

[Masse](Masse.csv) estimée tout compris, pince et interfaces incluses. Nominal hérité de 43,056 g avec pack de 22 g. À 23 g de pack, le modèle haut atteint 51,044 g et la marge vaut −1,044 g. À 27 g, elle tombe à −5,044 g. Le scénario à 49,521 g exige notamment un PCBA limité à 7,900 g. À 10 mg de plus par pièce supplémentaire, même ce scénario atteint 50,031 g. La marge réelle nécessite des pesées et des maxima garantis.

## Reproduire les contrôles

Depuis ce dossier, lancer `bash check.sh` avec KiCad 9 puis `python3 -B controle_s.py` pour comparer les rapports et tableaux au témoin. Pour reconstruire dans une copie du dépôt avec H121 et H122 voisins, utiliser `bash construire.sh` avec pcbnew, NumPy, SciPy, Shapely et g++ C++20. Cette commande réécrit le PCB et ses rapports. Les essais historiques du comparatif sont archivés. Le contrôle de régression attend les défauts de S et ne vaut pas autorisation de fabrication.
