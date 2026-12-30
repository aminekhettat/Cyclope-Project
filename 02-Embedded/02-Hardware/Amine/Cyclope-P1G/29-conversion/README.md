# F2 · Première zone routée du convertisseur

[PCB en cours](KiCad/Principal.kicad_pro) · [Liste des segments](segments.csv) · [Perçages](vias.csv) · [DRC et parité](drc.rpt) · [ERC](erc.rpt)

**Ne pas fabriquer.** La carte passe de 376 à 349 liaisons manquantes. KiCad ne relève aucune autre violation de géométrie ni divergence entre schéma et PCB. La zone ne peut pas fonctionner isolément. Il reste notamment à amener SYS et RUN_EN, raccorder DCDC_PG et achever la distribution 3,3 V.

![Détail du cuivre autour de U3](conversion.svg)

Le graphique représente la face avant et les vias. Les rectangles englobent les plages de cuivre, y compris les ancrages traversants. Les plans internes sont omis pour rendre le dessin lisible.

## Démarche

1. Repartir du lot 28 et de ses contraintes, sans modifier la nomenclature. Réserver In1 à la masse et In2 à V33. Vérifier la continuité après chaque nouvelle percée.
2. Positionner C7 côté SYS et C8 côté V33, avec C5 et C9 en complément. Rapprocher R9 et R10 de la mesure FB du côté opposé à L1. Les axes LX1 et LX2 restent en face avant. Le retour GND central rejoint le plan entre les deux départs. Comparer les boucles et le prélèvement de tension à l’[exemple de routage TI du TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf). Le prélèvement de R9 sur le plan impose encore une comparaison avec une prise dédiée au condensateur de sortie.
3. Vérifier les dégagements de même réseau en complément du DRC. Le premier perçage de retour C5 à X 111,38 mm et Y 73,12 mm mordait de 0,03 mm sur le rectangle de la plage de masse A12 du connecteur USB. Le déplacer à X 111,07 mm laisse 0,28 mm. Sur les onze vias, la plus petite distance entre bord de perçage et rectangle d’une pastille numérotée est de 0,15 mm. Ce contrôle géométrique ne tient pas compte des dispersions du procédé. Confirmer le bouchage et la couverture de vernis auprès de JLCPCB.

## Modèle de pertes

|Liaison|Longueur des axes|Résistance calculée à 20 °C pour 35 µm|Pour 25 µm|
|---|---:|---:|---:|
|LX1|1,975 mm|3,33 mΩ|4,66 mΩ|
|LX2|1,991 mm|3,36 mΩ|4,70 mΩ|

Le [circuit LTspice](cuivre29.cir) impose un courant triangulaire à 2 MHz sur L1 de 470 nH et les deux résistances de cuivre. Les 96 cas combinent quatre courants moyens de 0,5 à 2 A, trois ondulations crête à crête, deux températures de cuivre, deux épaisseurs et deux hypothèses de réduction de largeur. La résistivité de calcul vaut 17,24 nΩ·m à 20 °C. La somme des résistances est multipliée par le carré du courant efficace. Pour un triangle idéal, ce carré vaut I_moy² + ΔI²/12.

Les [mesures](pertes.csv) donnent au maximum **49,72 mW** dans ces deux pistes et **29,44 mV** de chute résistive instantanée. L’écart relatif au calcul triangulaire idéal reste inférieur à 0,15 %. Les paliers de 1 ns et l’arrondi des longueurs font partie du modèle. La source impose le courant. Ces valeurs ne couvrent ni la régulation, ni les pertes dans le composant, ni la résistance de L1, ni l’effet de peau, ni l’échauffement de la coque. Il faut relever la tension 3,3 V au module, le courant réel et les températures en charge radio.

## Reproduction

Dans ce dossier, lancer `python3 implanter.py` puis `kicad-cli sch erc --exit-code-violations -o erc.rpt KiCad/Principal.kicad_sch`. Exécuter cuivre29.cir dans LTspice 26.2.1, puis `python3 controle.py` et `python3 plan.py` avec pcbnew 9.0.8 et Shapely. Les résultats LTspice sont comparés aux dimensions relues sur le PCB. Régénérer les coefficients du circuit après tout changement de géométrie. Le contrôle attend 349 liaisons ouvertes pour cette seule étape.
