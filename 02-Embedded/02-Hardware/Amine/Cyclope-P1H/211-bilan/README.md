# H211 · Décisions pour les équipes alimentation et firmware

Conserver H164 et les réserves du [bilan H205](../205-decision/README.md). Les cinq études suivantes complètent les conditions de démarrage et de maintien de la vidéo sur batterie. Elles ne changent ni le PCB ni le logiciel installé.

| Étape | Résultat vérifié | Conséquence pour la qualification |
|---|---|---|
| [H206](../206-batterie/README.md) | À 3,32 V à vide et 140 mΩ, 30 charges sur 72 respectent les critères statiques sans émission, aucune avec émission. | Mesurer simultanément SYS et les rails caméra au module. |
| [H207](../207-radio/README.md) | À 3,50 V à vide et 400 mΩ, la limite SYS ne permet que 219,8 mA au WROOM sur la charge vidéo la plus forte. | Obtenir les enveloppes radio et cellule réelles avant de fixer une politique d’émission. |
| [H208](../208-rebond/README.md) | Sur 10 368 transitions, le rebond à la frontière SYS atteint 240,45 mV. | Inhiber les nouvelles tentatives déclenchées par la seule remontée de tension. |
| [H209](../209-surveillance/README.md) | 432 coupures demandées et aucune reprise sur 8 640 sollicitations dans la même session du banc. | Éprouver le maintien du défaut après reset et sans mesures. Vérifier la décharge physique et la coupure de la radio. |
| [H210](../210-attentes/README.md) | Le contrôle additionnel refuse les 56 attentes trop courtes et accepte les huit conformes. | Chronométrer depuis les fronts réels et prévoir la perte d’une alimentation pendant une étape bloquante. |

Le [registre](Registre.csv) consolide 197 constats historiques ouverts, dont 105 en F3. L’[audit](audit.py) vérifie les résultats précédents et les nouveaux tableaux. Pour reproduire sous jetable.py à priorité basse, utiliser `python3 cpu.py audit python3 audit.py` puis `python3 cpu.py registre python3 registre.py`. Les admissions du [journal](ChargeCPU.csv) suivent la même règle que les calculs. Le journal de H175 reste actif et son résultat ne vaut pas fin normale.

**Point de reprise.** La mesure aval, le critère de panne traversante de U153 et les limites physiques du module restent ouverts. La prochaine vérification logicielle doit couvrir une perte de mesure au milieu de l’armement et la persistance du défaut entre deux sessions. Aucun seuil de coupure de batterie ni délai de reprise produit n’est validé par ces essais.
