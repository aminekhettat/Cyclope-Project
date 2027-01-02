# H334 · Distribution de puissance de H333

Les calculs reprennent le solveur de [H232](../232-courant/README.md) et les 27 trajets d’origine sur la [carte H333](../333-angle/Correction/Cyclope.kicad_pcb). Les résistances sont extraites à nouveau sur le cuivre rempli. Le premier jeu J correspond à la cible. P est une sensibilité historique avec cuivre intérieur plus épais. Le profil de contrôle PCBWay reste informatif.

Les coefficients de section et les températures sont des hypothèses de calcul. La réduction à 80 % de la conductance des feuilles ne représente pas exactement une gravure locale. La métallisation des trous et les épaisseurs minimales finies restent à obtenir. Conserver les conditions de [H232](../232-courant/README.md) pour comparer à périmètre égal, avec les mêmes durées et simultanéités. Aucune valeur issue de ce modèle ne constitue une mesure ou un accord de fabrication.

## Reproduction et contrôle

Exécuter sous jetable.py à priorité basse avec les dépendances des éléments finis de H232 et la garde CPU. Le script `bash recalcul.sh` compare l’empreinte de H333, extrait les sections et calcule les deux hypothèses. Exécuter ensuite `python3 cpu.py comparaison python3 comparer.py` et `python3 cpu.py coupes python3 coupes.py`. Utiliser une copie de travail sans CSV antérieur pour tout changement de géométrie. La présence d’une matrice Z permet de reprendre le lot, à condition de vérifier la présence des tables de couches et de tubes associées.

Le premier contrôle de [continuité géométrique](Passages.csv) indique un passage équivalent V33 vers la radio de 3 mil² contre 5 sur H227 sous hypothèse J. Le trajet vers le cœur passe de 4 à 3 mil² et CHGLED de 4 à 2. Il s’agit du dernier palier entier conservant un chemin dans le modèle de réduction de section. Les chemins parallèles, la répartition des courants et la dissipation nécessitent le calcul complémentaire.

## Résultat de la campagne

**Alimentation caméra et charge à qualifier avant fabrication.** Les 46 matrices ont convergé selon le critère interne. Les [72 comparaisons de maillage](Convergence.csv) donnent au pire 0,7912 % sur le retour de la prise dans le cas P. Les [94 bilans de puissance](Controle.csv) recoupent les pertes des feuilles et des parois. Cette précision numérique ne couvre pas les tolérances de fabrication. Le [tableau des trajets](Synthese.csv) distingue conditions de service et contraintes maintenues. Les 27 trajets sont évalués sous deux hypothèses de cuivre. Pour J, 14 sont hors du domaine de l’abaque, six dépassent le filtre dans au moins un cas, cinq présentent une réserve conditionnelle et deux sont étudiés en impulsion seule.

À 70 °C sur J, les [écarts avec H227](Evolution.csv) situent la principale dégradation sur V33. La résistance aller vers le WROOM passe de 97,760 à 105,031 mΩ et le retour de 17,002 à 17,300 mΩ. La boucle propre vaut 122,331 mΩ. En présence de plusieurs charges, utiliser les chutes signées du [bilan simultané](Retour-J.csv). Les courants dans le plan de masse sont partagés.

### Profil Capture_TX

Les [marges de tension](Marges-J.csv) sont exprimées en volts au-dessus du seuil, avec un signe négatif en cas de défaut. Sous 3,70 V à vide et 140 mΩ de cellule, le cycle imposé dure 200 ms. Il combine 140 ms au repos, 40 ms de capture avec le WROOM à 95 mA, 19,9 ms de radio puis 100 µs de sollicitation simultanée. Le modèle maintient les charges à chaque plateau. Il ignore les réserves dynamiques et les oscillations de la régulation.

| Point contrôlé | Seuil de travail | Marge pendant les 40 ms | Marge sur les 100 µs |
|---|---:|---:|---:|
| VSYS | 3,200 V | +368,87 mV | +173,57 mV |
| WROOM | 3,000 V | +74,48 mV | +46,07 mV |
| DOVDD au module | 2,705 V | −7,20 mV | −44,65 mV |
| AVDD au module | 2,605 V | +84,06 mV | +80,37 mV |
| DVDD au module | 1,430 V | +11,13 mV | +2,58 mV |

Le calcul de capture donne 2,69780 V sur DOVDD contre 2,69772 V sur H227. À 3,32 V à vide, la garde VSYS pendant la capture tombe à −23,74 mV. La commande de capture doit donc être conditionnée à la réserve disponible et à l’état de la cellule. La tension de batterie à vide seule ne garantit pas la tension caméra.

### Sections et charge

Les [coupes traversant tout le courant](Coupes.csv) confirment trois étranglements avec les hypothèses J. Pour la sollicitation de charge active à 424 mA efficaces, la largeur finie demandée par le filtre à +10 K est de 0,281 mm à 30 µm. USB5 offre 0,192 mm et VBUS 0,156 mm dans cette hypothèse. Les déficits calculés sont de 90 et 130 mA. En charge seule à 321 mA efficaces, la marge vaut +12,8 mA sur USB5 et −27,2 mA sur VBUS. Sur BAT en In2, le passage de 0,192 mm à 14 µm ne représente que 4,17 mil², sous la borne de l’abaque. Pour 320 mA, la largeur finie visée est 0,384 mm. Aucun échauffement local exact ne se déduit de ces seuls passages.

La [recherche de consigne](LimiteCharge.csv) inclut les retours de masse. Pour rester à 264 mA efficaces dans ce filtre, elle donne 262,55 mA en charge seule et au plus 147,62 mA en charge active pour les deux limites d’entrée testées. Ce sont des bornes théoriques, sans tolérance de réglage, sans garantie du profil usine ni validation du courant USB autorisé. Vérifier la plus petite valeur programmable convenant à l’ensemble du cycle, les temps de charge et la terminaison avant toute décision. Ne pas modifier le profil AXP sur cette seule base.

[AMDEC](AMDEC.csv) · [Détail des sections](Sections.csv) · [Journal](ChargeCPU.csv)
