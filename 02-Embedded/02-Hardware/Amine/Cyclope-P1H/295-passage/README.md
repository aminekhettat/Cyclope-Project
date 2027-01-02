# H295 · Passage au verso refusé

Les deux essais repartent de H294. Les [axes](Axes.csv) et [rectangles des pastilles](Pads.csv) décrivent cette entrée en millimètres. La colonne de couche utilise 0 pour le dessus, 2 pour le dessous, 6 pour In2 et −1 pour les traversants.

Le premier essai transfère GPIO12 au verso et ajoute une traversée près de Q2. Le second décale la traversée et R28. Tous deux produisent 53 écarts projet. Le premier comporte 8 courts-circuits et 4 croisements. Le second comporte 12 courts-circuits, 2 croisements et un chevauchement de cours. Le dégagement réel du coude de GPIO12 au bord sous J1 vaut 0,4568 mm contre 0,50 mm requis. La via ESP_EN se trouve sur ce passage. Zéro ouverture et parité correcte ne compensent pas ces défauts.

Ne pas utiliser ces tracés. Les [rapports du premier essai](essai1/test-reports/) et [du second](test-reports/) suffisent à justifier le rejet. Pour reproduire dans un espace jetable, choisir le fichier optimiser.py correspondant et lancer `bash essai.sh` à la racine de la copie H295. H294 reste le point de départ.
