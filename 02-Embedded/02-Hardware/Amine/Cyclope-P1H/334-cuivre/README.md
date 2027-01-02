# H334 · Distribution de puissance de H333

Les calculs reprennent le solveur de [H232](../232-courant/README.md) et les 27 trajets d’origine sur la [carte H333](../333-angle/Correction/Cyclope.kicad_pcb). Les résistances sont extraites à nouveau sur le cuivre rempli. Le premier jeu J correspond à la cible. P est une sensibilité historique avec cuivre intérieur plus épais. Le profil de contrôle PCBWay reste informatif.

Les coefficients de section et les températures sont des hypothèses de calcul. La réduction à 80 % de la conductance des feuilles ne représente pas exactement une gravure locale. La métallisation des trous et les épaisseurs minimales finies restent à obtenir. Conserver les conditions de [H232](../232-courant/README.md) pour comparer à périmètre égal, avec les mêmes durées et simultanéités. Aucune valeur issue de ce modèle ne constitue une mesure ou un accord de fabrication.

## Reproduction et contrôle

Exécuter sous jetable.py à priorité basse avec les dépendances des éléments finis de H232 et la garde CPU. Le script `bash recalcul.sh` compare l’empreinte de H333, extrait les sections et calcule les deux hypothèses. Exécuter ensuite `python3 cpu.py comparaison python3 comparer.py` et `python3 cpu.py coupes python3 coupes.py`. Utiliser une copie de travail sans CSV antérieur pour tout changement de géométrie. La présence d’une matrice Z permet de reprendre le lot, à condition de vérifier la présence des tables de couches et de tubes associées.

Le premier contrôle de [continuité géométrique](Passages.csv) indique un passage équivalent V33 vers la radio de 3 mil² contre 5 sur H227 sous hypothèse J. Le trajet vers le cœur passe de 4 à 3 mil² et CHGLED de 4 à 2. Il s’agit du dernier palier entier conservant un chemin dans le modèle de réduction de section. Les chemins parallèles, la répartition des courants et la dissipation nécessitent le calcul complémentaire.
