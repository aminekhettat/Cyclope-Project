# F2, F3 et F9 · Essai de routage sur six couches

Le couloir du [lot 31](../31-batterie/README.md) laisse une partie de In3 libre pour des pistes. Les signaux USB, les horloges et les pistes d’alimentation restent sur les faces. In1 et In4 sont à la masse, In2 distribue le 3,3 V. Les deux cartes sont **incomplètes**. Aucun fichier de fabrication à utiliser.

|Projet|Largeur et isolation nominales des signaux|Vias|Connexions à réaliser|Dont VIO|Écart USB maximal sens A / B|
|---|---:|---:|---:|---:|---:|
|[fin](KiCad/fin/Principal.kicad_pro)|0,11 mm|182|91|7|20,90 / 55,41 ps|
|[dense](KiCad/dense/Principal.kicad_pro)|0,10 mm|180|87|10|10,18 / 47,24 ps|

Les deux projets ont un ERC vierge, zéro violation géométrique et zéro divergence schéma-carte. Les rapports DRC signalent néanmoins les [connexions manquantes](reseaux.csv), dont la masse d’une zone, PCLK, VBUS et USB5. Ne pas mettre sous tension. La largeur plus fine réduit le nombre total de liaisons manquantes de quatre, mais dégrade la distribution VIO. Prévoir une zone VIO et revoir la position des circuits concernés. Vérifier également les données caméra Y4 et Y7 qui empruntent In3 sur dense. Recalculer les plans après routage car les dégagements de vias modifient la section utile.

## Reproduire les essais

1. Installer les dépendances des lots 30 et 31. Lancer `bash rejouer.sh /tmp/test32fin fin` puis `bash rejouer.sh /tmp/test32dense dense` dans deux destinations neuves. Le moteur réserve 0,4 mm autour de la forme nominale BAT et accorde la priorité à USB, aux retours et aux liaisons courtes. L’option de négociation reste désactivée pour ces deux essais. Le contrôle final relit chaque carte remplie avec KiCad. Vérifier aussi le schéma par `kicad-cli sch erc`. Les fichiers fin.txt et dense.txt décrivent les ajouts sur grille de 50 µm.
2. Sur les cartes archivées, lancer `python3 mesurer.py`. Vérifier les [longueurs](chemins.csv) et [distances entre perçages et plages](vias.csv). Le plus petit écart calculé vaut 0,15 mm, sous réserve de la tolérance de perçage. Le diamètre de via est 0,40 mm avec trou 0,20 mm. Obtenir une confirmation DFM de [JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities/) avant choix industriel.
3. Simuler [usb32.cir](usb32.cir) sous LTspice 26.2.1, puis lancer `python3 simulations.py`. Les [72 essais](usb32.csv) balaient les deux cartes et orientations, trois impédances simples, trois fronts et deux capacités de via. Chaque trajet J1 vers résistance traverse un via. Les tronçons résistance vers U4 restent sur une face. Le modèle prend 6 ps/mm et compare les passages à 0,825 V. Il exclut les dérivations des contacts réversibles, les discontinuités de retour, le couplage et la réponse réelle du PHY. Vérifier ensuite la paire différentielle sur empilage fournisseur et à l’oscilloscope dans les deux orientations.
