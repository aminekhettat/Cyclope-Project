# H128 · Critères de la copie de convergence

Conserver le schéma H127, le contour H72, les connecteurs et l’ensemble des protections. Limiter les changements de placement à C25, C27, R27, TP1 et TP17. Refermer SDA, IO46_PD et TP1_RX, avancer PWROK et RESETB sans ouvrir de nouvelle liaison. Maintenir les onze voies vidéo et les alimentations déjà continues. Comparer les 99 réseaux puis contrôler la parité, les plans et les jeux de la nappe.

| Allocation | Preuve requise avant validation du produit | État H128 |
|---|---|---|
| HW F1–F2 | USB 5 V sans PD, démarrage sur carte vierge, ESD, appel de courant, protection, recharge seule et reprise | Continuité partielle du système, essais électriques requis |
| HW F3–F4 | AXP2101, commutation des rails, absence de retour, séquence et temps de capture de l’OV3660 | DVP continu, commande et alimentation incomplètes |
| HW et firmware F5–F7 | Veille profonde, appui long, bouton coincé, reprise après défaut, trois boutons et remontée des erreurs | Interdit de conclure sur un réseau ouvert |
| CAO F8 | Accès J2 et J3 sans retourner la carte, antenne, étanchéité, pince, vibrations, chaleur et 50 g au pire cas | Jeux nominaux seulement, masse hors cible |
| Intégration F9 | Tous les repères lisibles et points de test accessibles | Repères présents, accès physique à qualifier |

Un DRC géométrique propre ne suffit pas. Exiger zéro connexion ouverte, les essais fonctionnels, la qualification mécanique et la revue des risques avant fabrication. Toute dérogation reste soumise au propriétaire.

## Interface AXP2101

HW doit confirmer que le lot tolère les rappels de 2,2 kΩ vers V33 en fonctionnement, au reset et lorsque les alimentations sont déséquilibrées. Mesurer les fronts aux deux extrémités, avec le gabarit puis sans celui-ci. Firmware doit démarrer les essais à 100 kHz après validation électrique et traiter les absences d’acquittement sans activer la caméra. Le passage à 400 kHz reste conditionné aux mesures et à la spécification du lot. CAO doit vérifier le dégagement de la pointe au nouveau TP17 et au TP1 sur produit assemblé.
