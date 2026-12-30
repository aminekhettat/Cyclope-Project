# 04 · Intégration du monobloc BAT6 sur branche de lunettes

**Statut — maquette de contrôle d’encombrement.** Ouvrir [Cyclope-BAT6.blend](Cyclope-BAT6.blend) avec Blender 5. Les corps géométriques représentent les réservations nécessaires. La commande côté tempe, la prise USB, le trajet de la nappe, la fixation interne et le bilan thermique empêchent encore de figer la coque.

![Coque, couronne avant et commandes latérales](ferme.png)
![Volumes intérieurs et carte issue du contour KiCad](ouvert.png)
![Prise basse avec son obturateur et paire de pinces](dessous.png)

## Ce que le modèle permet de vérifier

Le repère a pour origine optique longitudinale x = 0. La caméra regarde vers les x décroissants. Les cotes sont en mm. Les [huit sommets du PCB](contour.csv) et les [interfaces](interfaces.csv) proviennent du projet KiCad de l’étape 03, sans réduire la carte à un rectangle. Le retour de 1,5 mm sous le module est conservé. La largeur de 20,5 mm est locale. La transformation est x = X KiCad − 70, z = 70 − Y KiCad. Le plan médian du PCB est à y = 2. Le module U4 est inchangé.

|Paramètre|Choix provisoire et justification|
|---|---|
|Corps hors reliefs|102 × 18 × 31,4 mm. Parois nominales 1,2 mm, couvercle 1,2 mm et interface périphérique collée de 0,3 mm. À 17 mm le gabarit USB déborde de 0,2 mm. À 18 mm le jeu transversal est de 0,3 mm, à 19 mm de 0,8 mm. Voir [jeux.csv](jeux.csv).|
|Batterie|Réserve pour pack 44 × 9 × 22, sans effort appliqué par les pinces. Vérification préliminaire jusqu’à 11 mm d’épaisseur. La cellule réelle, sa protection, sa dilatation et le faisceau restent à choisir.|
|J3|Enveloppe d’essai de 8,5 mm à partir de la carte. Vérifier la [série PH](https://www.mouser.com/catalog/specsheets/JST_1082024_B3H_PH_SM4_TB_LF_SN.pdf), la contrepartie et la courbure des fils dans les 0,8 mm résiduels. Prévoir un connecteur latéral ou déplacer J3 vers le pack si le rayon des fils ne passe pas.|
|Touches|SW3, SW2 et SW1 à x = 26, 33 et 40. Une membrane commune porte un, deux et trois reliefs. Le [poussoir KMR2](https://static6.arrow.com/aropdfconversion/fa0eb3e6f06c1f0d9b2ceef71301417876890ad2/kmr2.pdf) est représenté à 1,9 mm de haut avec un jeu initial de 0,2 mm avant appui. Mesurer course et force après vieillissement.|
|Gauche et droite|Activer une seule collection de fixation A ou B. Ne pas retourner le produit, pour conserver la prise en dessous. Sur A, la membrane peut être côté peau. Comparer à une commande supérieure par renvoi mécanique avant de retenir cette position.|
|Étanchéité|Le cordon d’assemblage collé est une variante du joint démontable de la revue. Les deux systèmes ne se cumulent pas. Le bouchon, la couronne et les attaches sont des réservations. Concevoir drainage, retenue, portée de vitre, fermeture de maintenance et séparation véritable du port humide. Aucun indice IP acquis.|

### USB · Un jeu transversal positif ne suffit pas

La bouche supposée à z = −11,45 est en retrait de 4,25 mm du fond extérieur. La vérification [insertion.csv](insertion.csv) balaie trois gabarits de surmoulage et quatre reculs par rapport au plan de bouche. Seuls deux des douze cas passent, une fiche de 12 × 6 mm avec 0,7 ou 1 mm de retrait. La coque et le débord de carte gênent d’autres gabarits. Les essais ne préjugent pas de la cote réelle de la prise [HRO](https://www.hestore.hu/prod_getfile.php?id=21618), à mesurer sur échantillons.

Une [découpe de 0,8 mm](bord.py) sur la portion droite a été testée sur copie puis rejetée. Elle introduit [28 violations](bord-drc.rpt), dont des proximités de BOOT, V28 et VBUS au bord. Le [DRC de la carte retenue](drc.rpt) reste vierge. Reprendre le positionnement de J1 lors de la prochaine implantation et vérifier avec le surmoulage des deux sens de branchement. Le gabarit Blender ne certifie pas l’insertion complète ni la rétention.

### Optique et tenue

La [fiche du module OV3660](https://www.iadiy.com/dvp-esp32-camera-module-ov3660) indique 8,5 × 8,5 mm et plusieurs choix d’optique. Pour un angle exploratoire de 120°, le diamètre libre de 8,6 mm limite déjà les rayons principaux à 104,6° pour 3,325 mm de recul. L’ouverture portée à 13,6 mm donne 120,7° avec 3,7 mm de recul et 0,3 mm de décentrage. À 4,2 mm elle échoue. Voir [visee.csv](visee.csv). Vérifier la position de pupille, les rayons marginaux, les reflets de vitre, le champ recadré et le flou sur mire.

Le [contrôle de maillage](solides.csv) trouve 52 solides fermés. Les [contacts de surfaces](contacts.csv) distinguent notamment les empreintes en appui sur PCB et les interfaces de montage. Un contact n’indique pas à lui seul une collision. Le test BVH ne détecte pas un solide entièrement inclus dans un autre sans intersection. L’isolation et le pack sont des volumes superposés volontairement. Les clips et les zones collées doivent être dimensionnés en résistance et en fatigue. Avant toute utilisation, ajouter les ancrages PCB, le maintien caméra, les dégagements de câbles et la nappe 24 voies. Rejouer V6b sur trois axes, puis V9a. Les passifs ne sont pas modélisés individuellement.

## Dissipation · Point bloquant

Le [banc LTspice](thermique.cir) fait varier la largeur, deux hypothèses d’obstruction, deux valeurs d’échange thermique et quatre courants, soit [48 cas](thermique.csv). L’aire géométrique est celle du parallélépipède. La convection est supposée réduite près de la monture. Il n’y a ni modèle de tête ni qualification de contact cutané. L’ambiance est de 35 °C, la puissance injectée est constante sous 3,7 V sur 2 h. Le réseau utilise 4 K/W du circuit vers la coque avant et 55 K/W entre demi-coques. Ces paramètres sont à recaler au banc.

À 18 mm et 250 mA, la face avant atteint 46,2 à 56,6 °C. Même à 200 mA, elle atteint 44 à 52,3 °C. Les variantes les plus chaudes seront coupées bien avant deux heures si les seuils exploratoires de la revue sont maintenus. **Aucune des trois largeurs ne démontre la tenue thermique.** Tester la réduction du rapport cyclique, la dissipation extérieure et le découplage de la face interne, puis comparer à une répartition en deux modules. Éloigner la batterie seule ne garantit pas de refroidir le processeur. La charge hors port reste un essai distinct. Le découpage rejeté au DRC n’entre pas dans la sélection thermique.

## Reproduire

Les fichiers Blender sont générés en millimètres depuis ce répertoire. On peut inspecter les rendus sans installer les logiciels.

```sh
# Exécuter thermique.cir avec LTspice en mode batch
python3 verifier.py
python3 bord.py
blender -b --factory-startup --python-exit-code 1 -P modele.py
blender -b Cyclope-BAT6.blend --python-exit-code 1 -P contacts.py
blender -b Cyclope-BAT6.blend --python-exit-code 1 -P insertion.py
```
