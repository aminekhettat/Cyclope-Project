# H10 · Empreinte du chargeur B

Le BQ25628RYKR C6055599 demande le boîtier TI RYK0018A à 18 contacts, sans plage centrale additionnelle. Le symbole [Charge](Charge.pdf) et l’[empreinte](KiCad/Cyclope.pretty/RYK0018A.kicad_mod) servent à la vérification du brochage sur la future monocarte. Le port J0 est virtuel. Cette feuille de contrôle ne constitue pas un schéma d’application.

## Vérification indépendante

Le [plan TI 4226526/A](https://www.ti.com/lit/ds/symlink/bq25628.pdf) est lu en vue de dessus. Les quatre contacts en L portent les numéros 1, 5, 10 et 14. La broche 18 présente une longueur distincte de 0,619 mm. Éviter les générateurs symétriques génériques. La broche 4 reçoit ILIM et la 5 TS_BIAS. Les lignes USB restent hors de ce chargeur. Voir [H09](../09-charge/README.md) pour les simulations en amont.

1. `python3 -B empreinte.py` produit le cuivre, les ouvertures de pâte, le fichier [pastilles.csv](pastilles.csv) et un volume maximal 3,1 × 2,6 × 0,8 mm avec repère de la première broche. Le modèle VRML représente seulement le volume extérieur. Shapely est requis.
2. `python3 -B comparer.py chemin/vers/bq25628.pdf` vérifie l’empreinte SHA-256 de la révision C puis extrait via pdftocairo les vecteurs des pages 87 et 88. Les 18 boîtes de cuivre et 18 ouvertures du pochoir correspondent une à une, écart maximal 1,188 µm sur les coordonnées extrêmes après centrage. Ce contrôle géométrique ne vérifie ni la numérotation par OCR, ni le détail des rayons rentrants, ni la précision du fabricant. Les numéros proviennent de la lecture du dessin.
3. `python3 -B schema.py` génère le symbole, exporte le PDF, exécute ERC et compare 36 broches au câblage attendu. `python3 -B placement.py` charge l’empreinte avec pcbnew 9.0.8, contrôle chaque boîte de cuivre à 1 µm des cotes saisies puis vérifie la parité et le DRC sur une copie de travail temporaire. Aucun routage. Le projet source et les cartes témoins restent intacts.

## Résultats et limites

ERC, DRC et parité à zéro sur U91 seul, sans dérogation. Chaque réseau a un unique contact physique, ce qui explique le compteur de liaisons manquantes nul. Les ports passifs ne contrôlent pas le sens électrique du montage futur. La projection occupe 13,628 mm² avec cour et épaisseur de trait. Le prix indicatif H05 de 2,351 à 3,2177 USD est déjà compté. Une référence et un placement. Le convertisseur à inductance, son filtrage, ses boucles de courant, sa dissipation et la carte complète restent à vérifier.

Les pastilles laissent 0,20 mm entre cuivres. Avec une expansion hypothétique de masque de 0,05 mm par bord, il reste 0,10 mm de pont, sans réserve par rapport à la [capacité publiée par JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities/) en vert 1 oz. Ne pas imposer cette expansion avant accord de fabrication. Vérifier masque réel, stencil, orientation CPL et première pièce assemblée. Le contrôle PCBA, les essais de brasage et l’intégration mécanique globale restent ouverts.
