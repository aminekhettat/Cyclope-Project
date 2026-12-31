# 85 · Couper EN sur la carte qui reçoit la commande

**Essai sur banc uniquement. Utiliser les deux cartes 85 ensemble.** Le fil violet 6 devient INH à la place du témoin ARM. La rangée de pastilles conserve la même forme. Le mélange des versions présente un risque électrique et doit être exclu avant raccordement.

[Principale 85](KiCad/Marge/Principal.kicad_pro) · [Schéma principal, feuille 03](Principal.pdf) · [Verrou 85](KiCad/Protege.kicad_pro) · [Schéma du verrou](Protege.pdf) · [Maquette Blender](Cyclope-Interdit.blend) · [Câblage](liaisons.csv) · [Achats](ensemble.csv)

## Décision pour l’équipe

Retenir cette paire pour les essais de coupure du faisceau. En cas de rupture du fil 5, le verrou peut encore imposer l’arrêt par le fil 6. La rupture du fil 6 seul provoque la coupure dans les modèles étudiés. Les deux commandes proviennent toujours de RUN. Une sortie RUN bloquée haute peut donc neutraliser ces deux chemins. L’arrivée de l’USB avant SYS reste critique.

![Principe de la commande et du blocage](principe.svg)

Le dessin omet les protections, les rappels et les condensateurs pour suivre la logique. Lire les schémas KiCad pour le câblage complet.

|Ordre|Fil 5, RUN_EN|Fil 6, INH|Action locale|
|---|---|---|---|
|Arrêt avec SYS présent|Bas|Haut par R42|Q2 décharge C41 à travers R43.|
|Marche|Haut|Bas par Q1 et R27|Q2 libère EN. U3 reçoit la demande par R7.|
|Fil 5 rompu pendant la marche|Flottant côté faisceau|Bas jusqu’à un ordre d’arrêt|La charge de C41 peut maintenir la marche. L’ordre d’arrêt reste utilisable.|
|Fil 6 rompu|Selon le verrou|Haut côté caméra si SYS présent|La commande de marche ne peut plus libérer EN à sec.|

## Modifications et coût

- Sur le verrou, R28 de 4,7 kΩ reçoit RUN. R29 rappelle la grille de Q1 à zéro. Le [DMN2056U-7](https://jlcpcb.com/partdetail/C332302) pilote le fil 6 par R27 passée de 22 à 330 Ω. La mémoire ARM reste interne.
- Sur la principale, R42 de 10 kΩ relie SYS à INH. Q2 est un [DMG1012T-7 en SOT-523](https://jlcpcb.com/partdetail/C20512). Le premier choix en SOT-23 empiétait sur les trous de J1. Connecter la grille à INH, la source à la masse et le drain à EN par R43 de 22 Ω. Le filtre C41 de 2,2 µF reste en place.
- À 4,4 V, le diviseur de 10 kΩ et 330 Ω en marche consomme environ 426 µA, soit 0,85 mAh en deux heures sur SYS. La grille de Q2 se trouve vers 0,14 V hors décalage de masse. Vérifier la dispersion de conduction à chaud et le budget complet d’autonomie.
- [Relevé de cinq références JLCPCB](catalogue.csv). Les trois ajouts portent l’ensemble à 206 positions achetées et 63 codes. Seul C20512 ajoute un code. Pour C25104, le serveur a limité les requêtes. Le relevé réutilise la fiche datée du lot 77. Aucun stock réservé.

## 736 calculs LTspice

Les [résultats groupés](bilan.txt) sont issus de cinq bancs. Les deux seuils de lecture de EN sont 0,4 V et 1,2 V selon le [TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf). Une excursion au-dessus de 1,2 V signale une commande possible. Le modèle ne simule ni le démarrage interne du convertisseur ni V33.

|Banc|Observation|Décision|
|---|---|---|
|[Premier transistor](local.csv), 200 cas|Deux DMN2056U simulés avant la vérification d’encombrement.|Comparaison électrique uniquement. Le SOT-23 local est écarté.|
|[Version compacte](compact.csv), 200 cas|À sec et sans défaut, délai de marche maximal de 2,176 ms et délai d’arrêt de 0,116 ms. Avec pont de 1 kΩ vers USB, EN à l’arrêt reste sous 0,113 V si SYS est établi. Avec 100 Ω le pic atteint 0,943 V.|La dérivation locale a une limite. Relever aussi l’impulsion dans R43 et sa tenue en répétition.|
|[Coupure en marche](coupure.csv), 64 cas|Tous les essais sont en marche avant 9 ms. À 9 ms, le faisceau reste intact ou perd le fil 5, le 6 ou les deux. À 12,9 ms, EN peut atteindre 4,396 V après perte du seul fil 5 sous fuite de 1 kΩ. Après l’ordre d’arrêt à 13 ms, maximum de 0,1152 V entre 14 et 18 ms, toutes configurations confondues.|La perte du seul fil 5 ne commande pas automatiquement l’arrêt. Tester la coupure par le fil 6 puis le redémarrage après réparation.|
|[Insertion USB](prise.csv), 144 cas|Avec une fuite de 1 kΩ et RUN bas, pic de 0,1123 V. Avec la même fuite et RUN haut, minimum de 1,053 V. Des transitoires sur INH peuvent atteindre 0,675 V en marche.|Le maintien en marche sous fuite reste à qualifier. Les masses et les fronts du câble sont modélisés.|
|[SYS tardif](batterie.csv), 128 cas|Avec une fuite de 1 kΩ, 18 cas sur 32 dépassent 1,2 V sur EN lorsque SYS dépasse 1,8 V. Pic de 3,75 V. La durée cumulée au-dessus des deux seuils atteint 190 µs. AON peut atteindre 2,2 V avant la montée de SYS dans le modèle avec diode de retour.|Bloquant pour la reprise après batterie vide. Mesurer les courants de retour et le délai réel entre USB et SYS.|

Les modes 0 à 9 du banc compact représentent respectivement le témoin, les fils 5 puis 6 ouverts, SYS tardif, R42 ouverte, Q1 puis Q2 court-circuités, un décalage de masse de 250 mV, un pont de 1 kΩ de INH à la masse et R28 ouverte. En modes 4, 5 ou 8 avec fuite USB de 1 kΩ, la tension de fin peut dépasser 2,84 V. Sur le banc de coupure, les codes 0 à 3 ont la signification indiquée dans sa ligne. Les facteurs de capacité et de seuil ne forment pas un plan statistique.

Les transistors sont représentés par des modèles de niveau 1 à capacités fixes, avec des hypothèses autour des [caractéristiques du DMG1012T](https://www.diodes.com/part/view/DMG1012T). Le banc batterie compare une diode de retour hypothétique à une sortie isolée. Il explore deux pentes de SYS et quatre retards. La tension de 1,8 V sert de repère de démarrage et ne caractérise pas le délai de filtrage interne. Valider sur oscilloscope avant toute conclusion sur une carte réelle.

## Routage et intégration

La [principale](Principal-drc.rpt) garde le tracé existant de la paire USB et les positions du lot 84. Les 322 vias incluent trois nouveaux passages de 0,15 mm avec pastille de 0,30 mm. Le retour de Q2 a son propre via de masse. L’[écart extérieur calculé](proximite.csv) entre INH et la masse près de J1 passe de 0,12 à 0,24 mm. Les mesures géométriques excluent les plans et englobent les pastilles dans des rectangles. Exiger un contrôle du remplissage et de la métallisation des vias dans les pastilles selon le [procédé POFV JLCPCB](https://jlcpcb.com/news/free-via-in-pad-6-20-layer-pcbs-pofv). Vérifier l’empilage huit couches et les retours sur le dossier fabricant.

Le [verrou](Protege-drc.rpt) conserve les 65 empreintes et le contour quatre couches. Trois routages ont été comparés. La reprise de SAFE rétablit [0,25 mm vers AON](voisinage.csv) sur la face avant. Blender vérifie les intersections des enveloppes nominales ajoutées et reprend les six fils du lot 82. Vérifier encore les tolérances, l’effort sur les fils, la rigidité de la cloison et l’étanchéité.

## Reproduire et réceptionner

Rejouer les cinq .cir dans LTspice 26. Puis lancer `bash verifier.sh` avec KiCad 9, pcbnew, Python, Blender 5 et Shapely. Les deux projets sont déjà routés. Les [contrôles](controle.txt) comparent les connexions aux lots précédents, les valeurs aux nomenclatures, les broches au cuivre et les pistes de la principale à la référence. Vérifier aussi les [ERC principal](Principal-erc.rpt) et [ERC verrou](Protege-erc.rpt).

1. Hors tension, identifier les révisions. Contrôler que J4.6 aboutit à TP41 et à Q2.1, et que J1.6 du verrou aboutit à R27.1. Écarter toute carte dont le sixième contact est relié à ARM.
2. Sur alimentation limitée avec charge fictive, enregistrer USB5, SYS, AON, EN, INH et V33. Vérifier un cycle volontaire avant chaque essai d’arrêt. Refaire avec batterie déchargée simulée puis charge seule. Aucun démarrage V33 ne doit survenir sans geste.
3. Couper les deux conducteurs de commande un à un et ensemble. Répéter avec des ponts calibrés. Surveiller la perte du rappel R42, la dissipation impulsionnelle de R43 et le courant vers la logique hors tension. Tester ensuite la perte du retour de masse séparément.
4. Reprendre le protocole [ESD](../02-esd/README.md) et les contrôles après vibrations et humidité. Les essais physiques et la tenue IEC restent à établir. IN1, IN34, IN37 à IN41 restent ouverts.
