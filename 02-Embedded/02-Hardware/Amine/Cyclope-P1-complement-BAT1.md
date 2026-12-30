# Cyclope GEN3 monobloc P1 — exigence de montage BAT1

La thermistance CTN doit être collée sur l’enveloppe isolante de la cellule avec un adhésif compatible validé par le fabricant du pack. Privilégier un pack livré avec la sonde déjà collée. Confirmer l’emplacement sur la grande face par mesure thermique, à distance du diffuseur. Immobiliser les fils sans traction ni pression ponctuelle sur la poche.

## Intégration
Complément à BOM-P1.csv, BAT1. Compter une sonde avec adhésif et fils par pack, sans double comptage si intégrés. Confirmer la courbe de la CTN et les seuils de l’entrée TS de l’AXP2101 selon les limites du pack.

Pour la LP112442 centrée, les flancs de masses.csv laissent 14 mm à l’intérieur. Avec 11 mm nominaux, il reste 1,5 mm par face avant tolérances, gonflement et maintien. Vérifier la surépaisseur locale et le passage des fils sans compression. Peser l’ensemble équipé et recalculer l’équilibre avant validation. La maquette actuelle représente un pack générique de 9 mm.

## Complément AMDEC T2
Une sonde décollée peut rester électriquement valide et sous-estimer la température en charge. Vérifier la tenue du collage après cycles thermiques et vibrations. Comparer à une sonde de référence sur la cellule et mesurer le retard. Sur banc avec simulateur de batterie, contrôler l’inhibition autonome de charge hors plage, sonde ouverte et en court-circuit.
