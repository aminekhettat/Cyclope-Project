# H79 · Réduction du pont de détection VBUS

F1 F7 F9 F18. Chercher un pont de deux résistances 0402 disponibles pour la supervision H68. Ne modifier ni les ponts UV et OV, ni la protection ESD, ni la limitation de courant. Conserver le TPS3808G01 et le rappel indépendant sur V33. Le signal de présence ne doit donner ni permission de charge, ni ordre de marche.

V1. Vérifier la fenêtre 4,35 à 4,75 V, fuite et seuils extrêmes, dissipation du pont à 20 V imposés, sensibilité au vieillissement. Comparer à H68 pour 264 et 470 nF en amont et 12 µF en aval, y compris défaut de séparation et retour de courant. Vérifier SENSE sous 95 % du seuil minimal à 2,98 ms du retrait. Rechercher aussi la durée d’une descente imposée depuis 5,5 V. Séparer du temps de réponse propre du superviseur.

V9. Après simulations seulement, construire un banc KiCad isolé de la carte produit si les seuils statiques initiaux sont dans la fenêtre. Contrôler ERC, géométrie, parité, coût, stock et évolution de la nomenclature.

## Contre-étude indépendante des protections

Maintenir dans le banc de détection H79 les ponts UV et OV de P1E. Dans un second banc distinct, élargir H66 au coefficient thermique des résistances. Vérifier si une substitution de R17 et R18 conserve les deux ponts indépendants avec seuil statique compris entre 5,25 et 5,50 V. Contrôler aussi le réarmement après défaut, la dissipation et la contribution au retrait. Aucun remplacement sur le produit.

Comparer enfin le détecteur H68 et le détecteur H79 sous la même protection candidate de 10,2 kΩ et 2,94 kΩ. Ne pas modifier le produit sur ce résultat isolé.
