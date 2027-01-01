# A81 · Accès à la caméra et à la batterie

**Décision de maquette** — écarter la prise H77 en l’état. Tester une tirette captive prémontée côté faisceau. L’insertion sans voir reste bloquante. Poursuivre les essais de changement de côté sans démontage avec les deux lames PA11 de [H77](../77-acces/README.md). La pince réversible reste la demande de référence.

[Exigences](exigences.md) · [Blender](Prise.blend) · [720 comparaisons](jeux.csv) · [AMDEC](AMDEC.csv) · [Essais physiques à réaliser](../77-acces/essais.csv)

## Ce que vérifie la CAO

Sur la variante X5.5 de 105,5 × 30 × 17 mm encore soumise à arbitrage, reprendre les [centres KiCad H70](../77-acces/faces.csv) côté B.Cu, le pack H78 majoré et la plaque fixe. L’accès se fait depuis +Y, capot ouvert à 90°. La longueur d’une boîte suit Z pour les connecteurs. Le jeu retenu est la plus grande séparation signée sur les trois axes, diminuée de 0,50 mm. Les résultats négatifs indiquent une réserve insuffisante. Les objets filaires montrent des positions alternatives.

|Geste|Obstacle|Jeu nominal en mm|Après réserve en mm|
|---|---|---:|---:|
|Prise H77, fermeture|Capot|0,30|−0,20|
|Prise H77, translation|B3|0,40|−0,10|
|Guide abaissé et décalé de 0,40 vers le bas, translation|B3|0,80|0,30|
|Tirette rangée|Capot|0,75|0,25|
|Doigt de 14 mm au contact du guide abaissé|B3 et J2|0,10|−0,40|
|Même gabarit sur la tirette déjà levée|B3 et J2|2,70|2,20|

Le [JST ACH trois voies](https://www.jst-mfg.com/product/pdf/eng/eACH.pdf) est représenté par 5,4 × 4,3 × 1,4 mm. La prise de 6 × 6 × 0,7 mm et le ruban de 4 × 9 × 0,15 mm sont des propositions. Valider le sens d’extraction et les efforts avec JST. Vérifier comment saisir le ruban à plat, le déployer, puis réinsérer par pression centrée. Une tirette seule ne résout pas la pression de branchement. Tester un poussoir captif sur le guide en cas d’échec. Interdire toute traction par les fils. Inclure les fils, leur courbure, les joints et les autres composants dans la CAO finale.

Pour [J2 Hirose](https://www.hirose.com/product/p/CL0586-0521-0-55), utiliser 16,1 × 6,4 × 2 mm, contacts en dessous, insertion horizontale et extrémité de nappe de 0,30 mm à confirmer. Les enveloppes pleines recouvrent les contacts et le flex RFQ de 0,45 et 0,36 mm sur leur axe le moins pénétré. Le logement interne manque dans cette représentation. Vérifier sur solides détaillés la profondeur, le renfort, la rotation du verrou avant et le détrompage. Le passage de nappe n’est pas validé.

## Masse et réception

Réserver 0,020 g en supplément pour ruban et ancrage, à peser. Le ruban seul occupe 5,4 mm³ soit 0,0081 g à 1,5 g/cm³ supposé. Le guide de 25,2 mm³ remplace celui de 46,8 mm³ sans crédit de masse. Le scénario H78 à pack cible reste à environ 43,06 g nominal et 51,04 g au pire avec incertitude. Seule la somme conditionnelle des [plafonds à parois conservées](../78-autonomie/contrat_parois.csv) donne 49,521 g avec mesure et tirette, soit 0,479 g de marge sans garantie fournisseur. Aucun verdict M50 favorable.

Confirmer le PCBA complet auprès de JLCPCB et les accessoires prémontés auprès de l’intégrateur. Seuls J2 et J3 doivent être raccordés localement. Sur maquette inerte, compléter A2 et A4 par la saisie à plat, le repérage du clic, la pression centrée puis la fermeture sans pincement. Consigner séparément les échecs de branchement et de retrait. Répéter A3 et A5 avec boutons accessibles, caméra droite et USB en bas après port à droite et à gauche. Aucun essai utilisateur, de vibration ou de tenue réalisé ici.

## Rejeu sur copie

```sh
blender -b ../78-autonomie/Pack102540.blend -t 2 --python-exit-code 1 -P cao.py
python3 controle.py
```
