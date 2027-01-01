# H207 · Courant disponible au WROOM pendant la capture

**Le budget dépend fortement de la résistance de cellule.** À 3,50 V à vide, le cas 140 mΩ supporte les 355 mA du modèle. À 400 mΩ, le budget descend à 220 mA environ dans la configuration vidéo la plus exigeante. Ces valeurs concernent uniquement SYS à 3,20 V. Le contrôle des rails de [H206](../206-batterie/README.md) reste nécessaire.

| Tension à vide | Courant WROOM sous 140 mΩ | Courant WROOM sous 400 mΩ |
|---|---:|---:|
| 3,32 V | 94,5 à 107,6 mA | 5,3 à 18,4 mA |
| 3,40 V | 248,9 à 262,0 mA | 100,8 à 114,0 mA |
| 3,50 V | ≥ 355 mA | 219,8 à 233,0 mA |
| 3,60 V | ≥ 355 mA | 338,3 à 351,5 mA |
| 3,70 V | ≥ 355 mA | ≥ 355 mA |

La [synthèse](Synthese.csv) donne les extrema des [720 configurations](Budget.csv). Chaque intervalle représente les 72 charges caméra, avec un plafond de recherche à 355 mA. Le courant inclut la consommation propre du module. Les chiffres inférieurs à 95 mA signifient que le profil de référence sans émission ne tient déjà plus. Aucun réglage Wi-Fi ni BLE n’est déduit des courants intermédiaires.

Le [calcul](budget.py) impose SYS à 3,20 V, reconstruit les chutes du convertisseur et des masses par superposition, puis détermine la source à vide nécessaire. Les [288 contrôles](Controle.csv) recoupent les points de 95 et 355 mA de H206 à moins de 0,02 µV. Les deux méthodes partagent les mêmes matrices et hypothèses de rendement. Cette concordance vérifie le calcul statique sans qualifier les crêtes radio, le comportement en limitation ou la cellule réelle.

Sous jetable.py à priorité basse, utiliser `python3 cpu.py budget python3 budget.py`. [Journal CPU](ChargeCPU.csv) et [AMDEC](AMDEC.csv).
