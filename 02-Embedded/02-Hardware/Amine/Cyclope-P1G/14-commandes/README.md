# 14 · F6, F7 et F8 · Une commande supérieure utilisable des deux côtés

**Proposition pour maquette passive** — disposer trois commandes en ligne sous une membrane supérieure continue. Un, deux et trois reliefs repèrent la sélection, le menu puis la marche. L’orientation de la caméra et de la prise basse reste identique pour les deux côtés. Valider les indices tactiles avec des utilisateurs, notamment avec gants et mains humides.

[Coque Blender](Cyclope-Commandes.blend) · [Carte de commande KiCad](KiCad/Touches.kicad_pro) · [Schéma](Touches.pdf) · [Liste des composants](nomenclature.csv)

![Touches sur la face supérieure](dessus.png)
![Platine et portée mécanique](platine.png)

## Arbitrage mécanique

La géométrie latérale de l’étape 07 risque de placer la commande côté peau. Le calcul du [renvoi par levier](geometries.csv) explore 84 combinaisons de pivot et d’entrée. L’effort est déduit du travail virtuel à la fin de la course, poussoir vertical guidé et contact glissant sans frottement. Les lignes inf signalent un point mort ou son franchissement. Parmi les configurations testées offrant les marges de contact de 0,04 mm et de passage de 0,1 mm avec au moins 0,05 mm de course, même le meilleur maximum atteint environ 18,5 N. Écarter cette famille de leviers.

Les [trois KMR232NGULCLFS](https://jlcpcb.com/partdetail/CK-KMR232NGULCLFS/C221681) sont conservés sur une carte indépendante de 34 × 8 × 1 mm. La maquette suppose 1,9 mm de hauteur, 3 N et une [course de 0,25 mm](https://www.digikey.com/en/products/detail/c-k/KMR232NG-ULC-LFS/2176545). Les [centres extraits de KiCad](positions.csv) se trouvent à 63,5, 73,5 et 83,5 mm. La carte et ses composants occupent la partie haute du compartiment, hors empreinte du pack en hauteur. Le modèle comporte 67 solides contrôlés individuellement. Les deux pinces alternatives ne se montent pas simultanément.

Les appuis latéraux transfèrent la charge à la coque et au couvercle. Pour un effort F appliqué au centre, chaque rive reçoit F/2. Le modèle de console donne une flèche F L³ / (6 E I) et I = b t³ / 12. Il suppose un encastrement rigide sur les deux faces. La première épaisseur de 1 mm, évaluée jusqu’à 0,9 mm au minimum, autorisait un contact à 5 N dans un des 24 cas de la première famille. Les longerons passent à 1,4 mm et la réserve de cellule descend de 1,6 mm par rapport à l’étape 07. Le jeu vertical avant déformation est de 1,1 mm. L’appui côté couvercle exige un maintien sur sa rive et une liaison mécanique effective.

Dans [appui.csv](appui.csv), filtrer les épaisseurs de 1,3 à 1,5 mm et les jeux de 0,6 et 1,1 mm. Les 24 cas à 10 N gardent au moins 0,328 mm dans ce modèle. À 3 N, la course totale nécessaire atteint 0,492 mm. Les modules de 1,2 à 2,2 GPa et les largeurs de reprise de 4 à 8 mm sont hypothétiques. Il reste à dimensionner les butées de surcharge, la retenue de la carte, le collage de la membrane et le passage du faisceau. Vérifier la déformation réelle, la fatigue, la dilatation, le gonflement du pack et les vibrations. Le [test USB rejoué](tolerance.csv) conserve 213 configurations dégagées sur 324. Aucun indice IP acquis.

## Circuit et limites en présence d’eau

[ERC](erc.rpt), [DRC et parité](drc.rpt) sans défaut. Retour cuivre sur les deux faces avec 12 vias et masse intercalée entre les trois signaux du faisceau. J1 est une zone de soudure sans pâte. Trois TVS TPD1E10B06 et trois résistances de 1 kΩ limitent le couplage vers le récepteur. Les [18 sensibilités du retour](retour.csv) illustrent le risque d’une liaison inductive, jusqu’à environ 50 V pour une variation de 1 A/ns et 50 nH. Ne pas supprimer la protection côté carte principale. Rejouer ES2 avec la liaison réelle et les deux positions de fixation.

La carte d’étude 07 conserve physiquement ses interrupteurs historiques. Pour intégrer le module, retirer les trois anciens interrupteurs, reprendre le faisceau et raccorder PB au verrou, sans le mettre en parallèle avec PWRON. Vérifier l’antenne à proximité du faisceau, la résistance à la traction, les détrompeurs et la [mise en panneau JLCPCB](https://jlcpcb.com/help/article/panelizing-your-pcb-for-assembly). La [capacité PCB](https://jlcpcb.com/capabilities/pcb-capabilities/) ne vaut pas accord pour l’assemblage de cette languette.

- [48 essais de faisceau](touches.csv) avec rebonds et fuites. Les douze cas avec 10 MΩ de fuite passent les limites exploratoires de 25 et 75 % de l’alimentation. Les douze cas à 10 kΩ échouent.
- [60 essais du verrou](humide.csv). Un film de 10 kΩ pendant 1,8 s puis son retrait provoque six départs sur six avec rappel de 47 kΩ. Avec [4,7 kΩ](Rappel.pdf), aucun départ à 10 kΩ ni à 4,7 kΩ et six détections du contact voulu. À 1 kΩ les six démarrages parasites persistent. Comparaison avec seuil de modèle à 40 %. Vérifier les vrais seuils de Schmitt, le courant de contact et la marge à chaud avant adoption. [Carte modifiée](Rappel/Protege.kicad_pro) contrôlée en [ERC](rappel-erc.rpt) et [DRC](rappel-drc.rpt).

Une entrée mouillée peut donc être confondue avec un appui. Maintenir ouverts MC2, MC6, MC8, N1 et ES2. Essais de ruissellement, sueur, séchage, contamination puis redémarrage volontaire sur charge factice indispensables.

## Reproduction

Lancer python3 humide.py puis LTspice -b sur les trois .cir. Lancer bash controle.sh avec les dépendances des étapes 06 et 07. Les fichiers sources et résultats sont relatifs au dossier. Le script régénère les cartes et la scène dans un Blender séparé.
