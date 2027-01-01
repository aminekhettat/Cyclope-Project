# H77 · Accéder aux connecteurs et changer de côté sans voir

**Décision proposée pour maquette** — garder le module droit et changer de côté par deux lames PA11 opposées solidaires du boîtier. L’utilisateur choisit la lame au toucher. Aucun retournement de caméra, aucune ouverture du logement et aucune pièce à ranger. Réserver le capot à l’assemblage et à la maintenance. La tenue, l’accès lorsque le vêtement est en place et la masse bloquent la validation. La solution à deux lames est une alternative à arbitrer à la pince unique réversible.

[Spécification A77](exigences.md) · [Blender](Acces.blend) · [Essais à renseigner](essais.csv) · [AMDEC](AMDEC.csv) · [Bilan de masse](masses.csv)

## Réception du PCBA

[Les capacités publiées de JLCPCB](https://jlcpcb.com/capabilities/pcb-assembly-capabilities) incluent la pose double face. Le [relevé H75](../75-pcba/catalogue.csv) identifie le Hirose FH12-24S-0.5SH(55) C202112 et le JST BM03B-ACHSS-GAN-ETF C5118705. Obtenir l’accord de montage sur les fichiers définitifs, incluant orientation, polarité, composants mécaniques, maintien, inspection et premier article. Aucune commande. Les pièces mécaniques, capot et interface thermique doivent arriver prémontées ou faire l’objet d’un accord d’intégration en amont pour limiter les opérations locales aux deux raccordements.

[KiCad](faces.csv) confirme sur la copie H70 les deux connecteurs côté B.Cu, en X/Z 13/−2,05 et 22/−0,40 mm. La P1E avec JST PH en F.Cu est incompatible. La copie H70 reste non routée avec 235 connexions ouvertes et les dix erreurs ERC connues. Aucune modification du circuit produit.

## Vérification des volumes

La [maquette H75](../75-pcba/README.md) utilise la variante X5.5 non approuvée de 105,5 × 30 × 17 mm hors pince. X croît de l’objectif vers la batterie, Z vers le haut et +Y vers le capot. Les volumes filaires représentent des positions ou passages alternatifs. La lame positive est représentée capot fermé. Les deux lames ajoutent ensemble 8 mm en épaisseur hors coque. La pince RFQ est masquée. L’USB reste en bas.

|Contrôle en mm|Résultat nominal|Décision|
|---|---|---|
|[Ouverture](rotation.csv) d’un panneau de 1 mm autour de l’arête haute, de 0 à 90° par pas de 1°, lame côté capot incluse|Minimum 0,30 côté USB|Maquetter charnière captive, verrou à clic et joint. Reprendre les efforts de pince sur le châssis fermé sans charger la cellule|
|Accès +Y de 10 mm à J2 et J3|Aluminium à 7,89 et 6,70. Pour J3, interférence de 0,60 avec B3 et 0,058 avec les contacts de nappe|Écarter la prise directe large de J3|
|Prise solidaire J3 de 6 × 6 × 1,3 et doigt de 14 au-dessus|0,40 vers B3, 0,70 pour le doigt, 0,30 au capot|Tester un relief détrompé prémonté sur la fiche. Vérifier effort, fils et rétention sur la paire [JST ACH](https://www.jst.com/wp-content/uploads/2025/12/eACH-1.pdf)|
|Réservation de levée de J2 de 5 × 12|0,15 au-dessus des contacts RFQ|Reprendre la nappe au bon centre. Vérifier accès au bord du verrou, ouverture complète et insertion droite sur [dessin Hirose](https://www.hirose.com/product/document?clcode=&documentid=D31648_en&documenttype=Catalog&lang=en&productname=&series=FH12). Aucun outil fin ni traction sur le levier|
|B1, B2, B3 sur le flanc|La pince RFQ coupe le passage de 10 devant B1. Avec les lames X 61 à 75, jeu minimum 6 pour une largeur de 18. Dégagement USB supérieur à 10|Tester avec vêtement réel. Si la face des boutons est plaquée contre le support, essayer des poussoirs à renvoi sur le chant haut et requalifier le joint|

Les [686 contrôles](passages.csv) utilisent des boîtes et des passages carrés. Une valeur négative indique un chevauchement sur le plus petit axe. Ces gabarits exploratoires ne représentent ni une population de doigts ni un calcul de tolérance. Les corps de J2 et J3 sont estimés. Le modèle ne prouve pas la trajectoire réelle du verrou, le rayon de nappe, la sortie des fils, les congés, l’étanchéité ou le clic. La charnière doit dégager la lèvre haute et les rails du joint. Le capot doit être captif avec butée, commande différenciée des boutons et retour tactile franc. Prévoir un repère en relief côté objectif et une entrée évasée au bord des lames. Vérifier la déformation et le fluage en PA11 avant sélection de l’épaisseur.

## Limite M50

Pour X5.5 et plaque compacte, le modèle passe de 45,22 à **45,04 g nominal** et de 55,15 à **54,92 g maximum estimé**. Avec 0,10 g de mesure, déficit de **5,02 g**. Les 35 scénarios restent hors limite. Remplacement du poste pince H74 par 840 mm³ de lames et 46,8 mm³ de prise. Hypothèses de calcul à confirmer par coupons, 1,00 puis 1,10 g/cm³ avec +12 % de volume au maximum, plus 0,15 puis 0,35 g pour les détails de fermeture et guidage. Soit 1,037 à 1,443 g pour ce sous-ensemble. Les autres postes H74 sont inchangés. Seule X5.5 a été contrôlée géométriquement ici. Les plafonds d’achat H74 restent conditionnels. Ne retirer aucune protection pour solder ce déficit.

## Reproduction

Depuis ce dossier, avec les dépendances de H70 et H75, exécuter sur une copie de travail.

```sh
/usr/bin/python3 -B faces.py
blender -b ../75-pcba/X55-appui.blend -t 2 --python-exit-code 1 -P cao.py
python3 -B controle.py
```
