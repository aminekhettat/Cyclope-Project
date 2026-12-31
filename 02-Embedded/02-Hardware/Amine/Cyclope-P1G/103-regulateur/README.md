# 103 · Quelle charge voit réellement la protection du faisceau ?

**Décision de revue** — Préférer les deux branches séparées du coupon 100 pour le prochain essai sur émulateur. Le point milieu commun augmente la marge de démarrage sur ouverture mais ralentit la coupure sur court-circuit. Aucun des deux montages n’est qualifié pour le produit.

|Grandeur|[Branches séparées](separe103.csv)|[Point milieu commun](commun103.csv)|
|---|---|---|
|Départs refusés sans fuite|0 sur 144|0 sur 144|
|Pic différentiel au départ avec C4 ouvert|22,02 mV|18,93 mV|
|Fuite 100 Ω mémorisée à 5 ms, C4 en court-circuit|48 sur 48|42 sur 48|
|Fuite 100 Ω mémorisée à 5,99 ms, toutes configurations|144 sur 144|144 sur 144|

La marge de la solution séparée face au seuil bas modélisé de 23,37 mV est de 1,35 mV. Sur les cartes intactes, l’écart entre les pics des deux modèles reste inférieur à 2 µV. Le courant statique total du verrou bouton maintenu atteint 7,75 mA. Les pointes de recharge atteignent 48,08 mA. La valeur de 5 ms est un repère de comparaison du modèle. Enregistrer les délais jusqu’à la chute de tension effective pour l’essai sur table.

Le [cas 220](../102-milieu/coins102.csv) ne se reproduit pas avec cette charge régulée dans les cas explorés. Plusieurs hypothèses ont changé ensemble, dont les capacités et la consommation de fond. Le résultat ne permet pas d’attribuer l’écart au seul bouton. Les risques de démarrage et de tenue du shunt restent ouverts.

## Répartition des courants

La résistance de 420 Ω utilisée précédemment donnait 10,48 mA à 4,4 V. Sur la carte du verrou, le bouton reçoit la sortie du TLV75528P. L’appui impose environ 2,8 V / (330 Ω + 68 Ω + 0,2 Ω) = 7,03 mA. Cet écart modifie la marge disponible pendant le démarrage. Il ne suffit pas de remplacer la résistance par une valeur plus élevée, car le régulateur charge ses propres condensateurs après le franchissement de son seuil de mise en service.

Les [connexions extraites de KiCad](controle.txt) permettent de reconstruire le modèle depuis les schémas du [verrou 90](../90-fronts/KiCad/Protege.kicad_sch) et des [touches 21](../21-humidite/KiCad/Limite/Touches.kicad_sch).

|Domaine|Éléments réels|Modèle du banc|
|---|---|---|
|SYS local au verrou|C11 et C12 directement sur le faisceau|2,3 µF avant déclassement|
|AON|C5, C6, C13 à C17 sur la sortie U5.5|2,8 µF avant déclassement|
|PB|R1 du verrou, C1, R1 des touches et SW1|330 Ω, 100 nF, 68 Ω et contact de 0,2 Ω|
|Autres consommateurs|Supervision, logique, sondes et rappels|33 kΩ sur SYS local et 4,7 kΩ sur AON, estimation à confirmer|

Les capacités de temporisation sur HOLD, TIMER et REL ne sont pas directement en parallèle sur AON. Le modèle agrège leur consommation dans la charge moyenne. Les commutations de la logique et ses courants transitoires restent à mesurer.

## Hypothèses et interprétation

Le [TLV755P, caractéristiques électriques et §6.3.1 à 6.3.2](https://www.ti.com/lit/ds/symlink/tlv755p.pdf) fournit les seuils montants 1,21 à 1,44 V, une hystérésis typique de 40 mV, un temps de démarrage typique de 550 µs et une voie interne de décharge de 120 Ω. La rampe linéaire de consigne, sa durée exploratoire de 250 µs ou 1 ms, la réserve de tension de 100 mV, la résistance de transfert de 0,5 Ω et la saturation du modèle à 0,5 A sont des hypothèses de calcul. Le modèle unidirectionnel ignore le courant inverse, le dépassement de tension et la régulation en fréquence. Le plafond de 0,9 A côté interrupteur reprend le cas 220 du lot 102. Les essais de forte surcharge du lot 102 restent nécessaires.

Chaque filtre est évalué sur 288 cas avec ou sans fuite de 100 Ω à 24 ms. Les capacités du verrou valent 55 ou 110 % du nominal. Les deux ensembles corrélés du comparateur restent ceux du [lot 102](../102-milieu/README.md). C4 est intact, ouvert ou court-circuité. Chaque série inclut le bouton relâché ou maintenu et deux niveaux de SYS. Les deux séries principales désactivent la décharge interne de U5 pour observer la tension résiduelle en cas de perte de cette fonction. Une série dédiée compare les deux comportements. 400 mV sert de repère de décharge, sans fixer un seuil garanti de remise à zéro de la logique.

## Reproduire et mesurer

1. Lancer `bash cartes.sh` avec KiCad 9 et pcbnew pour contrôler les quatre cartes en ERC et DRC avec parité. Les coupons [100](../100-rearmement/Depart.pdf) et [102](../102-milieu/Depart.pdf) sont mutuellement exclusifs. Conserver J7 au repos.
2. Lancer `python3 banc.py` puis LTspice 26.2.1 en mode batch sur les trois fichiers .cir. Recalculer avec `python3 bilan.py >bilan.txt` ou consulter [les résultats](bilan.txt). Les journaux sont fournis.
3. Sur émulateur limité, mesurer simultanément SYS local, AON, le courant de R1 du coupon, ALERTE et RUN_EN. Déclencher sur ON, puis sur la retombée d’ALERTE. Renseigner la [fiche vierge](mesures.csv) en distinguant chaque répétition. Contrôler la disparition de RUN_EN et l’absence de redémarrage après retour de SYS. Commencer sans défaut et sans batterie. Conditionner les essais de surcharge à la justification de la tenue du shunt et de la source.

## Sortie résiduelle après coupure

Dans les [32 essais de décharge](purge103.csv), l’intervalle entre la mémorisation de la surintensité et le passage de AON sous 0,4 V varie de 0,287 à 0,794 ms avec la voie interne et de 1,102 à 29,195 ms sans elle. Dans le [lot 101](../101-retour/README.md), AON était une fonction instantanée de SYS local. Cette hypothèse ne couvre pas la perte de la décharge active. Vérifier la tension réelle avant de relâcher la garde et observer SAFE, ARM et RUN pendant les creux. Les risques N2 et IN41 restent ouverts. La remise à zéro du verrou doit aussi être vérifiée pour un creux trop bref pour vider les condensateurs.

Le fichier mesures.csv est un modèle à copier avant saisie. Le script plan.py refuse d’écraser un fichier existant. Les 48 lignes définissent des configurations et ne constituent pas des résultats expérimentaux.
