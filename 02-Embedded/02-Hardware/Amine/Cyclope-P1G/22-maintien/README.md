# F6 · Maintien du verrou et tolérances latérales

**Retenir pour maquette passive les deux portées longitudinales.** Elles réduisent la portée libre à 20 mm. La cellule factice reste indépendante de la carte. Ni le collage ni les efforts de chute ne sont qualifiés.

![Portées du verrou](maintien.png)

[Maquette Blender](Cyclope-Maintien.blend) · [Dégagements](appuis.csv) · [Vibrations](vibration.csv) · [Tolérances](marges.csv) · [Cotes resserrées proposées](selection.csv)

## Interfaces

La maquette reprend le PCB Flanc100 de 41 × 20 × 0,8 mm du lot 21. Les deux appuis de 39 × 0,6 mm sont placés contre la paroi interne. Un joint de colle de 0,15 mm les relie en projection à la carte, face composants. Les deux butées laissent 0,2 mm au bord. Ces volumes sont des réserves d’intégration, à unir à la coque lors du choix du procédé. Les contacts des butées avec le corps sont intentionnels. Il reste à définir le passage du faisceau et la préparation du vernis pour garantir l’adhérence.

L’extraction des contours KiCad donne 0,975 mm du bord au premier dégagement de composant, donc 0,375 mm après réservation de la portée. Les plages J1, centrées sur le petit côté, sont exclues de ce calcul. Le capot et la carte sont représentés à cotes nominales. Le jeu ne doit pas servir à comprimer la cellule.

## Calcul reproductible

Dans LTspice, V(r) représente le déplacement relatif en mètres pour une accélération sinusoïdale de 1 g. Le circuit série résout m x'' + b x' + k x = m a avec k = 48 E I / L³, I = largeur × épaisseur³ / 12 et b = 2 ζ √(km). La masse ponctuelle au centre et les appuis simples sont des hypothèses. La résistance parasite de l’inductance est annulée explicitement. Dans un premier essai, son amortissement artificiel sous-estimait le pic jusqu’à 96 %. Avec 1 500 points par décade, l’écart maximal au calcul analytique du pic vaut 0,071 % sur 48 cas.

|Portée libre|Première fréquence estimée|Flèche maximale de 5 à 500 Hz à 5 g|Flèche maximale jusqu’à 10 kHz à 5 g|
|---|---:|---:|---:|
|41 mm|181 à 368 Hz|0,943 mm|0,943 mm|
|20 mm|763 à 1 547 Hz|0,00374 mm|0,0534 mm|

Masse de 2 ou 4 g, épaisseur de 0,72 ou 0,80 mm, module supposé de 12 ou 18 GPa, amortissement de 2 à 10 %. Les 5 g sont un cas d’étude. La charge moyenne sur l’adhésif à la fréquence propre atteint environ 0,105 MPa. Le modèle ignore la souplesse de la coque, les modes de torsion, les gradients de pelage et la fatigue.

## Décision de dimensionnement

Le premier balayage de 324 cas donne seulement 0,05 mm côté coque au pire, inférieur au pic calculé à la résonance. Avec une augmentation d’épaisseur de 0,5 mm par face du pack, 18 cas sur 81 donnent une marge nulle ou négative côté cellule. La seconde grille propose une position de portée à ±0,05 mm, un film de 0,12 à 0,18 mm et une hauteur montée de 1,55 mm maximum. Les marges statiques minimales passent à 0,22 mm côté paroi et 0,19 mm côté pack pour 0,25 mm supplémentaire par face. À 0,5 mm elles restent insuffisantes côté pack. Confirmer l’épaisseur maximale réelle, la protection diélectrique, toutes les hauteurs assemblées et les capabilités du procédé avant de figer ces valeurs.

Exécuter bash verifier.sh pour ERC, DRC, parité, dégagements et génération Blender. Exécuter rigidite22.cir sous LTspice puis python3 vibration.py et python3 tolerances.py. Sur faux pack dimensionné au maximum, mesurer les résonances suivant trois axes, vérifier les continuités et la visée pendant l’essai puis l’état des collages et l’étanchéité après vieillissement. IN2 reste ouvert.
