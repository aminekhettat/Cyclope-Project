# H206 · Capture en fin de décharge, H164

**Éviter l’émission simultanée ne suffit pas à garantir la capture à 3,32 V à vide.** Avec la cellule de 140 mΩ, les deux charges les plus fortes passent de peu sous la cible SYS même sans émission. Sur 72 charges sans émission, seules 30 respectent simultanément les critères statiques de la carte et du module à cette tension. Le nombre de points n’est pas une probabilité.

| Cellule | WROOM | Tension à vide requise pour SYS ≥ 3,20 V | SYS à 3,32 V à vide | SYS conforme | Ensemble conforme |
|---|---:|---:|---:|---:|---:|
| 140 mΩ | 95 mA | 3,3135 à 3,3203 V | 3,1997 à 3,2067 V | 70/72 | 30/72 |
| 140 mΩ | 355 mA | 3,4484 à 3,4553 V | 3,0534 à 3,0611 V | 0/72 | 0/72 |
| 400 mΩ | 95 mA | 3,3841 à 3,3951 V | 3,1209 à 3,1327 V | 0/72 | 0/72 |
| 400 mΩ | 355 mA | 3,6030 à 3,6141 V | 2,8605 à 2,8745 V | 0/72 | 0/72 |

## Méthode et limites

Le [calcul](limite.py) reprend les deux résistances de cellule de [H157](../157-camera/README.md) et les [144 charges H174](../174-horloge/README.md). Hors USB, 70 °C cuivre, boucle symétrique de 40 mΩ à 25 °C par alimentation, masses module séparées. Les tensions minimales avec garde sont 2,705 V pour IO et logique associée, 2,605 V pour AV, 1,430 V pour le cœur et 3 V au WROOM. La cible SYS est un critère de conception. Aucune valeur à vide n’est une consigne de coupure du pack.

À charge de sortie fixée, le convertisseur demande une puissance constante dans ce modèle. Les chutes résistives sont affines en courant d’entrée du convertisseur. Deux points à 3,70 et 4,10 V permettent de les identifier. On résout ensuite l’équation du second degré en retenant la racine à faible courant. Le solveur itératif H174 recoupe chaque limite à 1 µV au-dessus de la tension source calculée, ainsi que les 70 cas admissibles à 3,32 V. La première exécution comparait deux points de fonctionnement différents. La seconde calcule explicitement les marges au même point. Les [288 cas](Limites.csv) laissent la colonne Rails332_OK vide quand SYS est trop bas. Les calculs de SYS sous la cible supposent la charge maintenue et ne prédisent aucune réaction du PMIC.

La [synthèse](Bilan.csv) montre que le courant batterie atteint 611 mA à la frontière en émission. Le courant de bobine et les transitoires n’entrent pas dans ce maximum statique. La dispersion des contacts, les démarrages, le profil de décharge, les fronts [H179](../179-diagonale/README.md) et les masses [H204](../204-masses/README.md) interdisent de conclure sur l’autonomie réelle. Vérifier la tension sous charge avant autorisation caméra et avant émission. Éviter les tentatives de réarmement répétées après récupération de la tension à vide.

Reproduction sous jetable.py à priorité basse avec `python3 cpu.py meme_point python3 limite.py`. [Journal CPU](ChargeCPU.csv) et [AMDEC](AMDEC.csv).
