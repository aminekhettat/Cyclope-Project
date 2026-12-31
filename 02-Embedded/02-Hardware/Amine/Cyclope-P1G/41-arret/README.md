# 41 · Arrêt logiciel et télémétrie de la batterie

**Résultat de routage partiel.** [Ouvrir la carte](KiCad/Arret/Principal.kicad_pro). Les quatre liaisons manquantes de STOP et BAT_SCL du [lot 40](../40-amortissement/README.md) sont rétablies. Les 30 autres connexions ouvertes, dont TP12, VBUS et les synchronisations côté capteur, interdisent la mise sous tension. L’ESP32-S3, les composants et leur implantation restent inchangés.

## Suivre une commande d’arrêt

1. U401.11 pilote la grille de Q401. R402 de 10 kΩ la ramène à la masse quand le port est en entrée. Le [TCA9538, registres 1 et 3](https://www.ti.com/lit/ds/symlink/tca9538.pdf) démarre avec les directions en entrée et les données de sortie à un. Précharger le bit P6 à zéro avant de passer en sortie. Préserver les autres bits, en particulier P5 qui commande USB500.
2. En commande haute, Q401 tire MR_N vers la masse par J4.3 et J1.3 du [verrou](../24-detrompage/README.md). Le [TPS3808, sections 6 et 7.3.3](https://www.ti.com/lit/ds/symlink/tps3808.pdf) reconnaît un niveau bas jusqu’à 0,3 × SYS et un niveau haut à partir de 0,7 × SYS. La demande doit être capturée par le verrou avant la disparition de V33.
3. Vérifier séparément le bouton long, la tension RUN_EN et l’absence de redémarrage après insertion USB. Le banc de cette étape s’arrête à MR_N. Il ne modélise ni l’état interne du verrou ni le démarrage du convertisseur.

### Contrôle du cuivre

Le retour de R402 rejoint une masse voisine de Q401 en passant entre R403 et R114. Sa piste de 0,10 mm utilise le minimum de 0,10 mm de dégagement. La dérivation BAT destinée à la jauge contourne désormais U102 par la gauche pour laisser sortir SCL. Les deux vias principaux du trajet batterie ne changent pas. Le script distingue les pistes In4 des obstacles traversants et n’ajoute aucun signal sur ce plan partagé.

[ERC](Arret-erc.rpt) et [DRC avec parité](Arret-drc.rpt) sous KiCad 9.0.8 donnent zéro violation géométrique ou de schéma et zéro écart de parité. Les [269 vias](vias.csv) dont 52 en plage exigent encore la validation du procédé POFV. Le contrôle automatique recoupe les numéros de broches avec la [nomenclature](nomenclature.csv) et recherche les coupures dans le rapport. La longueur de cuivre de STOP est de 15,30 mm et celle de MR_N de 17,25 mm sur la carte principale, avec deux vias par signal.

### Simulation de défauts

Le [banc LTspice](arret41.cir) fait passer la commande en sortie haute de 50 à 100 µs, puis en haute impédance. V33 disparaît à 121 µs sauf dans le dernier scénario. Une rampe SYS de 3,4 à 4,4 V représente une perturbation à 400 µs. Les 16 combinaisons par ligne couvrent SYS initial à 3,4 ou 4,4 V, rappel interne de 70 ou 90 kΩ, seuil hypothétique de 1 ou 2,5 V et rampe de 10 ns ou 20 µs. Les résultats comptent les cas qui atteignent le niveau demandé.

|[Cas](arret41.csv)|Repos haut|Commande basse|Retour haut|Haut pendant la rampe|
|---|---:|---:|---:|---:|
|Nominal|16|16|16|16|
|R402 ouverte|8|16|0|0|
|MR_N coupé|16|0|16|16|
|Fuite de 100 kΩ de MR_N vers la masse|0|16|0|0|
|Fuite de 10 kΩ de V33 vers STOP|8|16|16|16|
|V33 maintenue après remise en entrée|16|16|16|16|

La rampe est comparée au seuil haut final de 3,08 V sur toute la fenêtre. Un résultat sous le seuil haut peut correspondre à un état indéterminé. Q401 est un interrupteur à seuil avec capacités estimées. Les résultats sur nœud flottant dépendent des fuites supposées. Mesurer la grille, MR_N, SAFE, RUN_EN et V33 sur émulateur de cellule et charge fictive. Répéter avec le faisceau réel, à chaud et après vibration. Le risque IN9 reste ouvert.

## Lire la jauge

BAT_SCL relie GPIO48, U102.7, U401.14, R109 et TP19. BAT_SDA relie GPIO47, U102.8, U401.15, R110 et TP18. Les résistances de rappel sont de 2,2 kΩ. Les longueurs cumulées des branches avec 1 mm par via sont de 59,57 et 46,33 mm.

Le [modèle RC](bus41.cir) ajoute 0,10 ou 0,25 pF/mm aux capacités imposées. Les [120 calculs](bus41.csv) comparent la montée de 30 à 70 % et la capacité totale aux limites usuelles de la [spécification I²C de NXP, tableau 11](https://www.nxp.com/docs/en/user-guide/UM10204.pdf). Le modèle ne vérifie pas les temps de maintien ni la récupération du bus.

|Charge avant pistes|Montée maximale|100 kHz, 1 µs et 400 pF|400 kHz, 300 ns et 400 pF|
|---|---:|---:|---:|
|40 pF|104 ns|24/24|24/24|
|100 pF|217 ns|24/24|24/24|
|150 pF|311 ns|24/24|15/24|
|250 pF|499 ns|24/24|0/24|
|400 pF|782 ns|0/24|0/24|

Commencer à 100 kHz. Mesurer au plus loin sur les deux lignes, avec la capacité des sondes. À 400 pF avant ajout du cuivre, le budget de capacité est dépassé malgré une montée inférieure à 1 µs. Tester les lectures de jauge et la signalisation de données périmées pendant la capture radio. La disponibilité du niveau de charge et l’annonce sur téléphone restent à valider.

## Reproduire

Depuis ce dossier, lancer `bash rejouer.sh "$(mktemp -d)"` avec g++, KiCad 9, pcbnew, NumPy et Shapely. Les modifications fixes de cuivre sont dans ajout.py et les chemins calculés dans Arret.txt. Lancer ensuite avec python3 les scripts controle.py, mesurer.py et modele.py. Simuler les deux fichiers .cir avec LTspice 26.2.1 en mode batch et exécuter `python3 essais.py`. Comparer les journaux et tableaux avec les résultats ci-dessus.
