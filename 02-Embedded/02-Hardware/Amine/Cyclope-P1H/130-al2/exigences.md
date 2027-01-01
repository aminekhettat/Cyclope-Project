# H130 · Critères de la copie de convergence

Conserver le schéma H129, les protections, le contour H72 et les connecteurs. Limiter les déplacements à C20, C35, R1 et R2. Relier les six pastilles AL2 sans régression sur les 99 réseaux. Vérifier la tension au pont, à U152 et à J2. Maintenir les onze voies vidéo et les plans.

| Allocation | Preuve requise avant validation du produit | État H130 |
|---|---|---|
| HW F1–F2 | USB 5 V sans PD, démarrage sur carte vierge, ESD, appel de courant, protection, recharge seule et reprise | Continuité partielle du système, essais électriques requis |
| HW F3–F4 | AXP2101, commutation des rails, absence de retour, séquence et temps de capture de l’OV3660 | DVP continu, commande et alimentation incomplètes |
| HW et firmware F5–F7 | Veille profonde, appui long, bouton coincé, reprise après défaut, trois boutons et remontée des erreurs | Interdit de conclure sur un réseau ouvert |
| CAO F8 | Accès J2 et J3 sans retourner la carte, antenne, étanchéité, pince, vibrations, chaleur et 50 g au pire cas | Jeux nominaux seulement, masse hors cible |
| Intégration F9 | Tous les repères lisibles et points de test accessibles | Repères présents, accès physique à qualifier |

Un DRC géométrique propre ne suffit pas. Exiger zéro connexion ouverte, les essais fonctionnels, la qualification mécanique et la revue des risques avant fabrication. Toute dérogation reste soumise au propriétaire.

## Interface AXP2101

HW doit confirmer que le lot tolère les rappels de 2,2 kΩ vers V33 en fonctionnement, au reset et lorsque les alimentations sont déséquilibrées. Mesurer les fronts aux deux extrémités, avec le gabarit puis sans celui-ci. Firmware doit démarrer les essais à 100 kHz après validation électrique et traiter les absences d’acquittement sans activer la caméra. Le passage à 400 kHz reste conditionné aux mesures et à la spécification du lot. CAO doit vérifier le dégagement de la pointe au nouveau TP17 et au TP1 sur produit assemblé.

## AL1 · Contrôle avant activation

Le firmware contrôle ADC_IO avant de valider EN_IO. Si la tension sort de sa plage ou si le délai expire, garder la caméra isolée et journaliser le défaut. HW doit établir ces seuils avec les tolérances du pont, de la référence et de la conversion, les transitoires, le retour de masse et la chute dans U151. Comparer à l’oscilloscope U1.18, R35.1, TP22, U151.1 et DOVDD à J2 en démarrage, charge maximale, arrêt et défaut. La mesure amont ne prouve ni la stabilité aval ni l’absence de retour hors tension.

## AL2 et alimentation du cœur

HW contrôle U1.19, R36.1, TP23, U152.1 et J2.21 pendant la montée puis sous charge. Le firmware doit inhiber EN_A si ADC_A est hors plage et maintenir le capteur en reset en cas de défaut. Vérifier l’état de GPIO3 pendant le démarrage avant de s’appuyer sur ADC_A. Mesurer DVDD sur J2.15 avec l’entrée d’U153 au minimum. Déterminer le courant simultané de la caméra et des traducteurs puis vérifier tous les cas de coupure de rail. La CAO doit garantir un accès à TP22, TP23 et aux points aval sans solliciter la nappe. Le logiciel mobile doit pouvoir récupérer le diagnostic de défaut conservé localement.
