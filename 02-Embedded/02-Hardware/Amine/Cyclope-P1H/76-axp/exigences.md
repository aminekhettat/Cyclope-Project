# H76 · État initial des convertisseurs intégrés

F1, F2, F7, F9, F18. Le démarrage autonome doit être sûr avant tout accès logiciel, y compris au branchement USB, au retour batterie, au réveil et après défaut. Aucune sortie non équipée ne doit commuter. Distinguer profil usine, configuration observée et séquences rapides. Ne neutraliser aucune protection. Exiger une instruction écrite du fabricant pour chaque paire de broches inutilisée et une capture corrélée sur le lot.

V2. Injecter des creux de retour normalisés sous et au-dessus de 85 %, pour chaque temporisation et sur impulsions séparées. Comparer les résultats à un calcul indépendant, y compris contrôles négatifs. Un modèle logique ne qualifie ni la tension d’une entrée flottante ni le délai réel de coupure.

V9. Recouper ERC, broches et pistes du témoin. Interdire le passage au routage sur simple lecture après démarrage.

V2 et V9. Recenser C1 au plus près de BAT, C2 et C3 au plus près de VSYS. Quantifier la sensibilité de VSYS à l’inductance de chaque branche de découplage et à la capacité effective. Comparer à conditions identiques les implantations symétrique et dissymétrique sur un front de charge. Ne pas déduire une inductance de la seule distance entre pastilles.

Après constat d’oscillations numériques sur les angles de la rampe de courant idéale, comparer un second modèle intégrant 100 nF locaux avec ESR et inductance de liaison. Vérifier les extrema par résolution d’état indépendante avant toute conclusion de placement.
