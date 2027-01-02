# H268 · Courant caméra résiduel pendant l’émission

**Condition pour tirer parti de la séparation des phases.** Au point de calcul de [H264](../264-cadence/README.md), limiter le résiduel caméra à 63,68 mA pour garder la moitié du gain si la répartition des trois courants reste proportionnelle. Si toute la charge résiduelle passe par le cœur, la plus petite limite calculée tombe à 58,95 mA. Ces valeurs n’incluent aucune marge de mesure ou de dispersion. Elles ne constituent ni un réglage firmware ni une autorisation de coupure des rails.

| Cuivre, cellule | Courant mixte pour garder 50 % du gain | Courant mixte annulant le gain | Budget mixte à 3,45 V à vide |
|---|---:|---:|---:|
| J, 140 mΩ | 63,68 mA | 127,24 mA | 73,52 mA |
| P, 140 mΩ | 63,68 mA | 127,25 mA | 127,49 mA |
| J, 400 mΩ | 63,69 mA | 127,24 mA | déficit de 78,08 mV dès 0 mA |
| P, 400 mΩ | 63,68 mA | 127,25 mA | déficit de 55,98 mV dès 0 mA |

Maintenir 80 mA sur DVDD, 12,8 mA sur DOVDD et 35 mA sur AVDD consomme le gain entier dans les quatre cas. La différence résiduelle de 0,27 à 0,47 mV vient aussi du changement de modèle des charges logiques entre capture et émission. Elle ne permet pas de classer les deux stratégies.

## Calcul et vérification

Le [calcul](courant.py) fixe SYS à 3,20 V, conserve 355 mA radio et 10 mA auxiliaires sur V33, à 70 °C cuivre et rendement imposé de 84 %. Le cœur est alimenté via V33. Les deux autres courants passent par les LDO du rail système. La phase de référence est celle de H264 avec SCCB libre, XCLK 20 MHz et PCLK 10 MHz. Le cas mixte fait varier les trois charges dans le rapport 80 / 12,8 / 35. Les essais sur un seul rail sont des sensibilités électriques, jamais des séquences proposées.

La racine à faible courant de l’équation de puissance donne le courant d’entrée du convertisseur. Les matrices de [H232](../232-courant/charges.py) donnent les chutes sur les trajets aller et retour et la tension à vide correspondante. Le solveur itératif de H232 recoupe les [144 points](Sensibilite.csv) et chaque seuil réalisable des [48 cas](Limites.csv) à 10 nA et 10 nV près. Les deux méthodes partagent les mêmes paramètres physiques. Rejouer avec `python3 cpu.py seuils python3 courant.py` sous environnement jetable à basse priorité. [Admission](ChargeCPU.csv).

## Essai à prévoir et allocation

- Firmware. Repérer fin de trame, dernière commande SCCB, entrée en repos et première émission réelle, y compris les émissions autonomes. Vérifier la première trame après reprise et la latence. Conserver la séquence de sécurité caméra.
- Matériel. Relever simultanément les courants de DVDD, DOVDD, AVDD, du pack et les minima de SYS et des tensions au capteur, sur chaque phase. Refaire le calcul avec les courants observés et leur incertitude. Contrôler séparément les transitoires et les retours hors tension.
- Système. La tension de 3,45 V sert de point de comparaison. À 400 mΩ, même un arrêt idéal de la caméra ne suffit pas à ce point. Les seuils de décharge, l’autonomie et la marge DOVDD en capture restent ouverts. Aucune modification matérielle.
