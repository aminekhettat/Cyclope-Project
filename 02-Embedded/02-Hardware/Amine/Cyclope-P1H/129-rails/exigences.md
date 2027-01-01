# H129 · Critères de la copie de convergence

Conserver le schéma H128, les protections, le contour H72 et les connecteurs. Limiter les déplacements à C6, C35 et R35. Raccorder les six pastilles AL1 sans régression sur les 99 réseaux. Vérifier la tension vue par le pont et celle disponible à U151. Maintenir les onze voies vidéo et la continuité des plans.

| Allocation | Preuve requise avant validation du produit | État H129 |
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
