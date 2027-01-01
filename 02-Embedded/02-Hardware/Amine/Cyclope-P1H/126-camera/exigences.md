# H126 · Critères de la copie de convergence

Conserver le schéma H125, le contour H72, les connecteurs et l’ensemble des protections. Limiter les changements de placement à C481, C482 et R23. Refermer CT1, LED_A et ADC_A sans ouvrir de nouvelle liaison. Maintenir les onze voies vidéo et les alimentations déjà continues. Comparer les 99 réseaux puis contrôler la parité, les plans et les jeux de la nappe.

| Allocation | Preuve requise avant validation du produit | État H126 |
|---|---|---|
| HW F1–F2 | USB 5 V sans PD, démarrage sur carte vierge, ESD, appel de courant, protection, recharge seule et reprise | Continuité partielle du système, essais électriques requis |
| HW F3–F4 | AXP2101, commutation des rails, absence de retour, séquence et temps de capture de l’OV3660 | DVP continu, commande et alimentation incomplètes |
| HW et firmware F5–F7 | Veille profonde, appui long, bouton coincé, reprise après défaut, trois boutons et remontée des erreurs | Interdit de conclure sur un réseau ouvert |
| CAO F8 | Accès J2 et J3 sans retourner la carte, antenne, étanchéité, pince, vibrations, chaleur et 50 g au pire cas | Jeux nominaux seulement, masse hors cible |
| Intégration F9 | Tous les repères lisibles et points de test accessibles | Repères présents, accès physique à qualifier |

Un DRC géométrique propre ne suffit pas. Exiger zéro connexion ouverte, les essais fonctionnels, la qualification mécanique et la revue des risques avant fabrication. Toute dérogation reste soumise au propriétaire.
