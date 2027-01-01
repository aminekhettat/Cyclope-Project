# H224 · Pourquoi les derniers tronçons étroits ne peuvent pas tous être élargis

**La majorité des écarts impose un changement de trajet.** Les calculs repartent de [H223](../223-led/README.md). Ils gardent les axes, les vias et les composants fixes. Le profil de référence reste à 0,15 mm pour l’isolement et 0,50 mm pour le bord.

## Largeurs

Le [calcul des jeux](largeurs.py) porte sur les 30 tronçons encore à 0,11 mm. Chaque tronçon est élargi seul à 0,13 mm. Le filtre utilise les jeux du profil expérimental renforcé, soit 0,11 mm sur les quatre paires de pistes du passage H159, 0,14 mm vers D6 et C110 pour les exceptions existantes, 0,15 mm ailleurs. Les zones de remplissage sont recalculées ensuite dans KiCad pour les candidats retenus.

- [24 tronçons](Largeurs.csv) échouent déjà au filtre géométrique.
- GPIO12 et ESP_EN ont chacun un tronçon à la limite exacte. Les élargir ensemble enlèverait encore 10 µm à leur jeu.
- Quatre essais individuels gardent plus de 1 µm de réserve. Ils concernent SDA, EN_CORE et deux tronçons GPIO13. La réserve individuelle ne garantit pas la réserve après modification des deux voisins.

## Retrait du bord

Les [neuf portions horizontales](Obstacles.csv) à Y inférieur à 63,57 mm ont été projetées séparément à Y = 63,57 mm, soit 0,505 mm du bord pour 0,13 mm de largeur. Chacune rencontre au moins un obstacle sous le jeu standard de 0,15 mm. Le déplacement direct de CHGLED laisserait par exemple 0,065 mm à J2.MP et SW2.1. VRTC recouvrirait la piste AL1 sur la première portion et une couronne de via DOVDD sur la seconde. Cette [projection](marge.py) ne reconstruit pas les coudes. Elle ne démontre pas l’impossibilité d’un autre itinéraire.

Sous jetable.py à priorité basse, utiliser `python3 cpu.py diagnostic python3 marge.py` puis `python3 cpu.py largeurs python3 largeurs.py`. [Journal CPU](ChargeCPU.csv) et [AMDEC](AMDEC.csv).
