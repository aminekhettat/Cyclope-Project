# H75 · Quelle masse réserver à la carte assemblée ?

**Garder le PCB de 1 mm sur quatre couches pour la prochaine maquette.** La réduction à 0,8 mm économise environ 0,4 g sur X5.5 et multiplie la déformation théorique par 1,95 au nominal. Tester un appui isolant supplémentaire dans la coque avant de modifier l’empilement. Le plafond de **7,90 g pour le PCBA** et les **50,00 g complets** restent à démontrer. Aucune modification du schéma ni du routage produit.

[Budget pour sept contours](budget.csv) · [Contrôle KiCad](kicad.csv) · [JLCPCB](catalogue.csv) · [Appui Blender](X55-appui.blend) · [AMDEC](AMDEC.csv) · [Protocole](rejouer.md)

## 1. Part du PCB et de la brasure

Le témoin P1E routé mesure 825 mm² avec son décrochement historique de 1,50 mm. Son contour diffère du H70 à 824,10 mm². Sur la copie P1E, union des zones, pistes et pastilles par couche, découpe au contour puis retrait des ouvertures de 171 vias traversants, douze trous métallisés de U4, quatre oblongs de J1 et deux perçages mécaniques. La [liste des perçages](perçages.csv) représente 10,05 mm² d’ouverture et 133,09 mm de périmètre métallisé. Les surfaces sont obtenues par polygonisation et les trous contrôlés analytiquement.

| Couche | Cuivre net en mm² | Occupation |
|---|---:|---:|
| F.Cu | 229,21 | 27,78 % |
| In1.Cu | 701,09 | 84,98 % |
| In2.Cu | 274,65 | 33,29 % |
| B.Cu | 195,34 | 23,68 % |

Les [exports SVG indépendants](traces.csv) s’écartent de moins de 0,55 % sur le cuivre. Le remplissage pondéré atteint 36,87 % pour 35 / 17,5 / 17,5 / 35 µm. Cela donne **1,824 g estimé pour le PCB nu P1E** avec 20 µm de métallisation de paroi, 1,85 et 8,96 g/cm³ pour FR4 et cuivre et 70 mg forfaitaires de finition. Cette couverture mesurée ne constitue pas un objectif de réduction du plan de masse.

Pour le pochoir, les tracés SVG divergent jusqu’à 6,23 %. Le calcul retient l’union des ouvertures [Gerber](pochoir.csv), à moins de 0,3 % de la géométrie KiCad. Sur la face arrière, la somme simple de 80,00 mm² inclut des flashes superposés, notamment sur J1. L’union donne 76,22 mm². Le support temporaire de [projection H68](projection.csv) réunit 121 empreintes dont les deux options C57 et R33. Q601 conserve par précaution son rectangle complet de 2,56 mm² en attente d’empreinte. Les 31 pastilles de test sont sans pâte. Cette projection neutralise les effets du placement final.

Avec 245,58 mm² réservés, pochoir de 0,10 mm, fraction métallique volumique de 50 %, densité d’alliage 7,4 g/cm³ et 25 mg pour les joints supplémentaires, on obtient 0,116 g. Cas haut de 0,13 mm, 60 %, 7,6 g/cm³ et 55 mg, soit 0,201 g. Confirmer pâte, pochoir et remplissage traversant avec l’assembleur.

### Projection X5.5 avec WROOM

| Épaisseur | Hypothèse | PCB nu | Brasure | Reste pour tous les composants | Reste hors U4 si U4 pèse 2,42 g |
|---|---|---:|---:|---:|---:|
| 1,0 mm | Couverture P1E | 2,268 | 0,116 | 5,516 | 3,096 |
| 1,0 mm | Réserve 65 % | 2,486 | 0,116 | 5,299 | 2,879 |
| 1,0 mm | Haut H74 | 3,325 | 0,201 | 4,374 | 1,954 |
| 0,8 mm | Couverture P1E | 1,886 | 0,116 | 5,899 | 3,479 |
| 0,8 mm | Réserve 65 % | 2,103 | 0,116 | 5,681 | 3,261 |
| 0,8 mm | Haut | 2,910 | 0,201 | 4,789 | 2,369 |

Les deux premières hypothèses par épaisseur gardent les perçages du témoin et extrapolent la fraction cuivrée au contour cible. L’hypothèse haute reprend 120 µm de cuivre cumulé plein sans crédit de trous, FR4 à 1,95, finition à 150 mg et majoration du contour de 0,20 mm par bord. Les [capacités JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities) indiquent ±10 % à partir de 1 mm et ±0,10 mm en dessous. À 1 mm, le résultat haut est vérifié sur les sept contours contre H74. Remplacer les hypothèses par les Gerber définitifs et les pesées du lot. À épaisseur totale fixée, la paroi métallisée remplace du stratifié autour du trou. Son volume est approché au premier ordre.

## 2. Contrôle de la nomenclature

Correspondance exacte des MPN sur les 53 codes distincts de P1E et H68 réunis. Au [relevé JLCPCB](catalogue.csv), les 50 références H68 sont signalées en stock pour 120 pièces codées, soit 11,56 à 19,17 USD par carte aux prix indicatifs des fiches. Quantités au lot et disponibilité à la date d’assemblage à confirmer. Ce calcul exclut options, frais de pose, PCB, batterie et caméra. La P1E comptait 84 pièces codées. L’objectif de réduction de BOM reste ouvert.

Ne pas utiliser les [champs de masse LCSC](masses_lcsc.csv) comme garantie de masse montée. Le script lit seulement l’objet du produit demandé, en écartant les recommandations de la page. « double » signifie que deux champs du même site coïncident à l’arrondi, sans indépendance métrologique. Cinq codes divergent entre les deux champs. La somme naïve H68 serait de 7,504 g de composants seuls.

- [WROOM C2913202](https://www.lcsc.com/product-detail/C2913202.html) donne 2,42 g contre 2,148 g brut chez [TME](https://www.tme.eu/en/details/esp32s3-wrm1-16r8/iot-wifi-bluetooth-modules/espressif/esp32-s3-wroom-1-n16r8/). Ne pas retenir les 2,40 g de H74 comme borne garantie.
- [J2 C202112](https://www.lcsc.com/product-detail/C202112.html) donne 625 mg contre 270 mg pour la même référence chez [Mouser](https://www.mouser.co.uk/en/ProductDetail/Hirose-Connector/FH12-24S-0.5SH55?qs=Ux3WWAnHpjDGmuhYLgxkoQ%3D%3D).
- Pour [C45783](https://www.lcsc.com/product-detail/C45783.html), les champs donnent 80 et 44 mg contre 6,4 mg chez [Mouser](https://www.mouser.co.uk/en/ProductDetail/Samsung-Electro-Mechanics/CL21A226MAQNNNE?qs=yOVawPpwOwn5SPpGykCwnw%3D%3D). Les cinq pièces représentent à elles seules 368 mg d’écart entre les extrêmes.

Priorité de réception selon les [contributions indicatives](priorites.csv). Peser les circuits nus du même panneau, les modules et connecteurs hors emballage puis les assemblages complets équipés des options les plus lourdes. Relever lots, tare, effectif, maximum individuel et incertitude. Les pesées groupées des passifs servent à estimer une moyenne. Elles ne bornent pas le maximum individuel. Maintenir les critères de [M50](../74-masse/README.md).

## 3. Appuis sous les trois boutons

Les [KMR232NGULCLFS](https://jlcpcb.com/partdetail/CK-KMR232NGULCLFS/C221681) sont donnés à 3 N. Le calcul à 4 N teste la sensibilité de la membrane. Modèle de poutre sur les deux lignes d’appui H72, largeur 19,55 mm, module supposé de 15 à 20 GPa. Les 1 200 [résultats de déplacement](flexion.csv) incluent les points sous B2 et B3 en pression simultanée. Le modèle ignore la torsion, la rigidité du blindage, les découpes, la viscoélasticité et la flexibilité des parois. Les réactions négatives exigent une retenue supérieure capable de s’opposer au soulèvement.

À 20 GPa, 3 N et 50 mm de portée, B2 descend de 0,229 mm sur 1 mm et de 0,447 mm sur 0,8 mm sans appui central. Le cas B2 + B3 atteint 0,437 et 0,853 mm. Tester **une tête de 1 × 1 mm centrée à X 38,5 et Z 3,1** sous la carte. La garde minimale du témoin KiCad atteint 0,30 mm à un via. Réserver au placement un carré de 1,50 mm de côté protégé des perçages et des composants. Déduire jusqu’à 2,25 mm² du solde H72 si cette réserve est entièrement prise sur une zone libre. Préserver la continuité de la masse et vérifier les pistes sous appui.

La colonne uniforme de 11 mm flambe à 2,80 N dans le calcul encastré-libre à 1 650 MPa. La [base renforcée](colonne.csv) de 2,4 × 1,6 sur 8,4 mm prolongée par une tête de 2,6 mm porte ce résultat à 22,03 N. À 800 MPa il tombe à 10,68 N. La grille [avec jeu](couplage.csv) atteint 9,219 N dans le cas préchargé. La capacité réelle de reprise par la coque et les soudures doit être éprouvée. Le rapport du fichier colonne utilise les 7,831 N de la grille sans jeu, pas le cas préchargé. Volume ajouté de 34,856 mm³ soit environ 32,4 mg de PA12 à 0,93 g/cm³. Imputer cette masse au poste maintien de 0,60 g, avec congés et écarts de moulage encore à déterminer.

Pour X5.5 à 1 mm, 20 GPa et PA12 à 1 200 MPa, le modèle couplé donne 0,059 mm sous B2 + B3 à 3 N chacun, sans jeu. À 0,10 mm de jeu, le déplacement atteint 0,146 mm. Vérifier course disponible, vibration et déformation par mesure sous les touches sur les deux montages.

**Conflit CAO conservé.** La [copie Blender](X55-appui.blend) ajoute les deux volumes de l’appui à H74. La base laisse 0,30 mm au blindage et à la plaque. La tête recoupe de 0,50 mm le volume historique RFQ de U2, contrôlé séparément dans [jeu.csv](jeu.csv). P1E place U2 sur B.Cu en X 31,8 et Z −1. L’ancien volume n’est pas repris dans la copie. Confirmer la position de U2 sur la carte finale, les tolérances, la tenue RF et les contraintes de montage. Aucun déplacement de U2 effectué sur le produit.
