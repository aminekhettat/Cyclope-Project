# F1, F5 et F9 · Protéger D− dans les deux orientations du connecteur

**Choix intermédiaire pour le routage.** Garder le raccordement des deux entrées à D2. La carte reste à reprendre pour la transmission différentielle. Les scénarios ES1 et ES4 restent ouverts.

[Projet KiCad](KiCad/Paire/Principal.kicad_pro) · [Blender](Cyclope-Paire.blend) · [ERC](Paire-erc.rpt) · [DRC et parité](Paire-drc.rpt) · [Nomenclature](ensemble.csv)

## Du schéma au tracé

Le câble utilise les contacts A ou B selon son orientation. Sur 58, la piste de A7 vers R20 se séparait de D2 à 1,061 mm de la diode. Sur 59 les deux pistes se rejoignent près du connecteur et traversent D2. La diode reste une TPD1E05U06DPYR, C436349. Elle tourne de 90° et son centre passe de (113,70 mm, 70,00 mm) à (113,55 mm, 70,25 mm) sur B.Cu. Le retour rejoint le via existant à (114,10 mm, 69,35 mm) par une diagonale de 0,778 mm. Le perçage essayé à (113,80 mm, 69,55 mm) court-circuitait TMR sur la face opposée. Abandonner ce placement.

|Version et contact|J1 vers D2 en mm|Branche en mm|D− moins D+ en mm|Pic positif étudié en V|Décalage maximal en ps|
|---|---:|---:|---:|---:|---:|
|58 A|5,37|1,061|5,62|29,78|56,87|
|59 A|4,56|0|6,18|24,91|41,95|
|58 B|6,27|0|9,64|25,16|66,22|
|59 B|5,92|0|8,55|24,91|50,30|

Les [chemins](chemins.csv) suivent les axes des pistes, à raison de 1 mm par via. Les [écarts](ecarts.csv) cumulent les segments de chaque côté des résistances. La longueur de cuivre D− au dos, toutes branches incluses, descend de 16,69 à 12,17 mm. Le trajet actif A s’allonge de 0,57 mm. Le changement de position de la capacité de diode explique pourquoi il faut distinguer distance et temps de franchissement simulé.

## Deux expériences numériques

- [ESD](esd59.cir) et [96 mesures](mesures.csv). Même hypothèse de courant injecté et de caractéristique TLP que [l’étude 58](../58-esd/README.md). Les lignes de calcul 0 et 1 représentent 58 A et B. La ligne 2 couvre les deux orientations de 59. À 5 A, la pire excursion négative du modèle passe de −22,78 à −17,90 V. Ces valeurs concernent le point de départ de la ligne protégée. Seul l’essai sur appareil complet peut établir l’immunité suivant [IEC 61000-4-2:2025](https://webstore.iec.ch/en/publication/68954).
- [Transmission](paire59.cir) et [72 mesures](signaux.csv). Deux fronts complémentaires de 1, 4 ou 12 ns traversent les résistances de 22 Ω. L’impédance de source supposée vaut 23 Ω. Chaque contact ajoute 0,5 pF. Seul le contact actif voit 45 Ω, l’autre reste à 1 GΩ. Les diodes sont représentées par 0,2 ou 0,6 pF. Le point intermédiaire inutilisé sur D− reçoit 1 fF pour conserver la même topologie. Les lignes indépendantes ont une impédance de 35, 45 ou 60 Ω et un retard de 6 ps/mm. Mesurer l’écart à 0,825 V, milieu de la tension finale sur cette charge. Le pire écart de mode commun à 0,825 V descend de 57,68 à 45,37 mV. Le montage ignore couplage, pertes, boîtier du circuit et câble. Il ne valide pas un diagramme de l’œil.

## Ce qui empêche de figer la carte

Le [guide USB Espressif](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html#usb) recommande des pistes parallèles de même longueur, 90 Ω différentiels à ±10 %, un plan continu et deux retours de masse à chaque transition. Le [contrôle des plans](plans.csv) échantillonne les axes tous les 20 µm au maximum sur In1 et In6. Il inclut les dégagements normaux des vias de signal. Le seuil de proximité de 0,5 mm est un indicateur interne. Il ne mesure ni le parallélisme ni l’impédance.

Sur F.Cu, 0,97 mm seulement des 26,69 mm de USB_DP sont à moins de 0,5 mm de l’axe opposé. Sur ces mêmes 26,69 mm, 1,39 mm se projettent hors du remplissage de masse. Les [deux vias GND proches de D−](traversees.csv) sont à 1,14 et 1,17 mm. Rechercher un couloir commun au-dessus d’une référence continue puis vérifier l’empilage réel avec JLCPCB. Confirmer l’impédance par coupon et mesurer les deux orientations avec programmation, réinitialisation et essais VE1 à VE4, en surveillant aussi le temporisateur de charge.

## Rejouer

Lancer les deux fichiers .cir dans LTspice puis bash verifier.sh sous KiCad 9 avec pcbnew, Shapely et Blender 5. La maquette reprend les 157 enveloppes. Aucune intersection de facettes détectée sur D2 hors PCB. Le nombre de vias reste à 307, les contrôles KiCad retrouvent zéro défaut et les 16 signaux caméra restent affectés. La liste de 176 positions sur les trois cartes reste identique au lot 55. Disponibilité et acceptation de fabrication à reconfirmer.
