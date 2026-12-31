# H32 · Préavis d’arrêt par la touche multifonction

**Proposition pour le prochain banc — T3.** Le premier seuil du TPS3424 démarre le produit lorsqu’il est arrêté. En marche, ce même événement interdit de nouveau la caméra jusqu’à une nouvelle séquence de commande. Le second seuil impose la coupure de puissance si la touche reste enfoncée. Ce préavis existe pour un appui maintenu. Il ne couvre ni une perte soudaine de tension, ni une interruption manquante. Aucun raccordement de maintien depuis le 3,3 V vers EN.

[Schéma T3](T3/Preavis.pdf) · [Calcul des temps](temps.txt) · [Résultats LTspice](bilan.txt) · [Budget](budget.csv) · [BOM projetées](projection.csv) · [AMDEC](AMDEC.csv)

## 1. Distinguer une action du porteur d’un seuil électronique

Les exigences [F2, F3, F7 et F8](../../Cyclope-P1F/Documents-R3/02-Fonctions.md) demandent une marche volontaire par appui long, un appui bref pour le menu en service, une commande d’arrêt et la prévention des réveils. Le [contrat R3](../../Cyclope-P1F/Documents-R3/04-Architecture.md) exclut le rappel de EN par la sortie du convertisseur. Les solutions H31 restent des témoins rejetés.

Le [TPS3424A11C13ADRLR](https://www.ti.com/lit/ds/symlink/tps3424.pdf), figure 6-1 et §§7.3.1 à 7.3.2, génère une impulsion INT basse à chaque seuil atteint. La version verrouillée active sa sortie au premier seuil, puis l’inactive au second. L’interruption du second seuil arrive trop tard pour anticiper la coupure. H32 exploite celle du premier. Pour une pression brève en marche, l’ESP doit lire le contact en amont du temporisateur.

**Limite documentaire.** La table des temps de SNVSCN9C page 9 donne −20 % dans les deux colonnes du temps long réglable. Les conditions indiquent 330 pF et 4,7 nF. Demander à TI la dispersion applicable aux autres valeurs et la borne supérieure correcte. La formule 0,422 s/nF et un stress de ±20 % sur chaque temporisateur servent au dimensionnement exploratoire. La grille ajoute ±5 % par condensateur et 0 ou 50 pF parasites indépendants. Cette dernière valeur n’est pas une garantie du montage chargé.

|Profil|C82 / C83|Premier seuil en s|Coupure forcée en s|Préavis minimal en s|
|---|---|---:|---:|---:|
|H27|330 pF / 4,7 nF|0,106–0,201|1,507–2,524|1,307|
|T1|2,2 / 4,7 nF|0,706–1,195|1,507–2,524|0,312|
|T2|3,3 / 4,7 nF|1,058–1,780|1,507–2,524|−0,273|
|T3|3,3 / 10 nF|1,058–1,780|3,207–5,343|1,427|

[256 coins calculés](temps.csv). H27 permettrait une mise en marche à 300 ms. T2 inverse les seuils dans 12 des 64 coins, en contradiction avec la condition tSP < tLP. Écarter cette association dès le calcul. T1 laisse peu de temps pour relâcher la touche. Avec T3, un appui de deux secondes dépasse le premier seuil et reste sous le second sur cette grille. Il faudra un retour non visuel indiquant quand relâcher et des essais avec les porteurs. Aucun temps d’usage n’est figé.

## 2. Arrêt matériel de la caméra

[U321 SN74HCS74](https://www.ti.com/lit/ds/symlink/sn74hcs74.pdf) réutilise la référence du verrou, dans un **deuxième boîtier** alimenté par V33. INT_N pilote les deux entrées PRE actives à zéro. En cas d’interruption, les deux sorties complémentaires passent à zéro. Elles y restent lorsque l’interruption se termine, tant que GPIO39 ne présente pas un nouveau front montant. À ce front, les deux bascules échantillonnent les demandes analogique et cœur. Les deux doivent être basses. U301 [SN74HCS08](https://www.ti.com/lit/ds/symlink/sn74hcs08.pdf) réalise les équations suivantes.

    OK    = /Q1 ET /Q2
    EN_IO = GPIO39 ET OK
    EN_A  = GPIO41 ET EN_IO
    EN_D  = GPIO42 ET EN_A

Les trois rappels bas de 10 kΩ restent sur les GPIO. Cette logique contrôle l’ordre des **demandes**. Elle ne mesure aucune tension réelle. Un front de GPIO39 peut précéder la mise à jour des sorties des bascules. Qualifier les impulsions brèves au niveau des trois LDO et les contraintes de préparation et maintien des entrées.

|Montage évalué|Observation|
|---|---|
|[Direct](direct/Preavis.pdf)|La fin de l’impulsion réautorise la caméra si la commande reste haute.|
|[Retour résistif](retour/Preavis.pdf)|Le retour de 1 kΩ fonctionne avec GPIO39 relâché en haute impédance. Avec une sortie bloquée haute, les quatre coins repartent. GPIO3 est en outre une broche de configuration au démarrage.|
|[Impulsion capacitive](front/Preavis.pdf)|Le couplage 330 pF atteint −0,444 V dans le modèle de clamp. Risque de reprise si le retour est ouvert.|
|[Une bascule](simple/Preavis.pdf)|Le front parasite de GPIO39 après inhibition relance les trois demandes restées hautes dans huit cas sur huit.|
|[Deux bascules](double/Preavis.pdf)|Les huit relances précédentes sont refusées. Une nouvelle séquence basse puis haute correctement ordonnée reste possible.|
|[T1](T1/Preavis.pdf) et [T3](T3/Preavis.pdf)|Deux bascules, nouveaux temps et diviseur 10/30 kΩ sur INT_N. GPIO3 conserve le rappel de configuration initial.|

[Préavis](preavis.csv) à impulsion raccourcie à 50 µs pour comparer les fronts. Cas 0 à 9 dans l’ordre, absence d’interruption, commande maintenue, GPIO bloqué haut, impulsion de 100 ns, ROM vierge, interruption prolongée, impulsion de 1 µs, retour ouvert, interruption absente et fuite. Les bancs [simple](bascule.csv), [double](double.csv) et [diviseur retenu](choix.csv) utilisent une impulsion de 50 ms et huit conditions initiales par scénario. Les valeurs 0 ou 1 des mémoires initiales sont forcées pour étudier une indétermination. En cas 11 avec GPIO39 haut dès le départ, quatre essais sur huit activent la caméra prématurément. Le cas 6 avec INT ouvert laisse les alimentations actives. Les modèles logiques ne prédisent ni la métastabilité ni les aléas internes.

## 3. Vérifications électriques et système

- [Entrée INT](int.csv) et [30 kΩ](div.csv). TI prescrit INT entre 0 et VDD du contrôleur. Le rappel seul vers V33 peut dépasser SYS de 326 mV à SYS = 3,16 V sur la grille. R87 de 10 kΩ et R321 de 30 kΩ limitent le niveau à 2,627 V. À SYS = 2,687 V la réserve est de 60 mV. À 2,50 V la plage recommandée est dépassée de 127 mV. Les réserves minimales haute et basse par rapport aux seuils hypothétiques de 70 et 20 % de V33 sont de 129 et 535 mV. Courant maximal de repos du diviseur en marche de 88,6 µA, soit 0,177 mAh sur deux heures au 3,3 V. Revoir la protection quand SYS s’effondre ou quand la caméra réinjecte du courant.
- [Lecture de touche](touche.csv). Q301 reçoit APPUI de U83 via R301 de 1 kΩ. R302 de 10 kΩ rappelle GPIO44 à V33. En régime nominal simulé le repos est au moins à 3,135 V et l’appui sous 1 mV. À V33 nul, excursions simulées de −57 à +90 mV. Vérifier le chargement du verrou, l’ESD et le démarrage UART. TP1 reste réservé à la mesure.
- [Verrou](usages.csv). Pour trois profils par réglage T1 et T3, pas de départ au branchement seul, à la touche déjà maintenue ou à la pression de 300 ms. En marche, 300 ms gardent la puissance et six secondes forcent l’arrêt. Les défauts PG injectés pendant le masquage de KILL passent encore dans le modèle. La répétition du masquage à chaque seuil court est une hypothèse à vérifier. Les signaux USB agissent uniquement sur SYS imposé. La charge réelle et la reprise de charge ne sont pas simulées ici.
- [Trois TLV755P](rails.csv). Pour accélérer les transitoires, l’inhibition dure 5 ms et le 3,3 V tombe 15 ms après la demande. Ce banc n’utilise pas les secondes de T3. DOVDD passe sous 49 mV après 4,9 ms. Avec commande transparente, la tension de cœur remonte à 1,507 V. Avec inhibition mémorisée, maximum 0,379 mV dans la fenêtre de 17 à 21 ms. L’absence de préavis laisse un excès DOVDD sur entrée atteignant 0,959 V à la coupure. Ce régime dépasse les limites et ne quantifie pas le dommage. Le modèle ne simule pas les retours des quinze lignes H29.

## 4. Contrat proposé pour le firmware

1. Précharger GPIO39, 41 et 42 à zéro et conserver la caméra en reset, MCLK coupé. Au démarrage, ignorer le geste initial jusqu’au relâchement stable lu sur GPIO44. Ne pas configurer le JTAG externe sur les entrées de commande.
2. En fonctionnement, mesurer APPUI et n’ouvrir le menu qu’au relâchement d’un geste bref qualifié. Proposer 300 ms pour le test et un délai d’arrêt normal à 800 ms pour T3. Il resterait 258 ms avant le premier seuil minimal calculé. Prouver que la fin de trame, l’invalidation distante, le blocage de l’horloge, RESETB et la descente ordonnée des rails tiennent dans ce temps. Sinon revoir le budget.
3. Déclencher STOP seulement après la séquence normale. Quand le logiciel est figé, l’impulsion matérielle interdit la caméra puis le maintien de la touche jusqu’au second seuil coupe la puissance. Si la touche est relâchée entre ces seuils, l’ESP peut rester alimenté avec caméra interdite. Ne pas relancer la caméra automatiquement.
4. La reprise délibérée exige GPIO41 et GPIO42 bas puis un nouveau front sur GPIO39, suivi des contrôles de H14. Vérifier l’état physique des rails. Aucun acquittement de réussite ne peut se déduire du seul ordre GPIO.

## 5. Coût et contrôles

[Budget consolidé](budget.csv), [nomenclatures par repère](projection.csv), [catalogue](catalogue.csv). T3 atteint 118 pièces et 51 références avec AXP2101, 11,75 à 18,69 USD indicatifs, ou 118 pièces et 54 références avec BQ25628 et MAX17048. Le chiffrage conserve le périmètre H28. T3 économise quatre poses et 9,29 mm² de rectangles face à H31 E. Le dépassement de P1E reste de 34 pièces et 17 codes en Ac. Le gain ne justifie aucune suppression de protection. Les huit poses supplémentaires face à H28 sont U301, U321, C301, C321, Q301, R301, R302 et R321.

C82 reprend [C1518207](https://jlcpcb.com/partdetail/C1518207) de C37, C83 devient [C85973](https://jlcpcb.com/partdetail/C85973) en 0603, 649 721 unités observées. R321 [C25776](https://jlcpcb.com/partdetail/C25776) est en 0402. Tous les ajouts sont projetés sur le PCB unique. Aucun approvisionnement lancé.

Sept sous-ensembles KiCad sur le contour d’essai, quatre couches. Zéro message ERC, zéro violation géométrique ou de parité aux seuils de 0,15 et 0,20 mm. Les liaisons restantes sont comptées dans budget.csv, dont 40 sur T3. [ERC](T3/erc.rpt), [DRC](T3/drc.rpt), [contrôle 0,20 mm](T3/drc-020.rpt). Les pads et nets de U84, U301 et U321 sont contrôlés par script. Les rapports ne couvrent pas les retours de masse, l’implantation complète, la CAO du boîtier ou la qualification JLCPCB.

## Reproduction

Lancer python3 temps.py et python3 variante.py. Ce dernier reconstruit les bancs double, usages et rails. Préparer les bibliothèques TI selon [H15](../15-ldo/README.md) et lancer les neuf fichiers .cir depuis le dossier de calcul avec LTspice 26.2.1 en mode -b. Normaliser les chemins des .log. Exécuter python3 controle.py pour produire les CSV. Les colonnes de bilan.txt pour les bascules correspondent aux comptages au-dessus de 0,9 V dans l’ordre early, on, cutoff, release, newio, newa, newd, endd. Les CSV contiennent les mesures SI. Exécuter ensuite python3 kicad.py avec pcbnew et python3 budget.py.

744 exécutions dont 16 avec modèles TI SBVM820 et SBVM828. Les autres bancs sont comportementaux. Les résultats séparent contrôleur, mémoire et alimentation. Aucune mesure sur prototype, aucune simulation globale en boucle fermée. Les critères non démontrés figurent dans l’AMDEC.
