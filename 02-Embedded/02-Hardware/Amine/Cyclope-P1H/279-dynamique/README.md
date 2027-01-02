# H279 · Tension locale du superviseur au démarrage

**Maintenir la temporisation matérielle et les contrôles de reprise.** La tension de U4 ne permet pas de dater précisément le franchissement de seuil de U81. Le passage de PG à 2 V dans les bancs réduits n’autorise aucune activation caméra. Les [séquences H257](../257-reset/README.md) et le [contrôle de décharge H277](../277-rearmement/README.md) restent nécessaires.

## Démarrage

[Premiers franchissements interpolés](Franchissements.csv) du seuil haut extrême de 3,15 V retenu pour U81. On applique aussi cette valeur à U4 pour comparer les dates, sans en faire le seuil du WROOM. Le banc Direct historique donne 400,768 µs sur U81 et 402,240 µs sur U4. Sur la partie acquise du banc RetourH227 corrigé, ces dates deviennent 400,747 et 401,927 µs.

La tension reconstruite de U81 autour de 3,15 V est sensible au trajet de masse. Sur [RetourH227](Passages.csv), la somme résistive avec le courant de source donne cinq franchissements montants jusqu’à 401,244 µs. Les quatre replis atteignent au plus 1,57 mV sous le seuil. Deux durées interpolées sont inférieures à une nanoseconde et dépendent de points isolés. En omettant le transfert de masse amont, on obtient un seul passage à 401,388 µs. La sortie brute franchit 3,15 V à 401,276 µs.

Ces franchissements ne démontrent aucun rebond du signal RESET. Ils dépendent du seuil réel, du filtrage local, de la réponse du superviseur et de la résolution du solveur. Surveiller simultanément U81.4 par rapport à U81.1, PG, ESP_EN, la sortie de U301 et les rails caméra. Vérifier la dernière libération avec le délai du superviseur. Ne pas retenir les durées subnanoseconde comme contraintes de conception.

## Méthode et contrôles

1. [Calcul](local.py) sur la trace complète Direct et les intervalles disponibles de DirectV1 et RetourH227. Les deux premiers gardent la résistance surestimée de [H271](../271-banc/README.md). La dernière date de trace figure dans le tableau des franchissements. Les intervalles incomplets sont absents des bilans de courant.
2. Reconstituer le courant de la branche radio par intégration exacte du dipôle RL entre deux points de tension interpolés linéairement. Le [contrôle de charge](Liaison.csv) retranche le courant radio et la variation des charges des quatre condensateurs avec ESR. Le résidu moyen maximal reste sous 1,2 µA sur ces fenêtres. Le calcul vérifie la perte de liaison Direct de [H266](../266-energie/Port.csv) de 650 à 700 µs à 0,1 nJ près.
3. Utiliser les [résistances de transfert](Gains.csv) de [H269](../269-supervision/README.md), cuivre J à 70 °C sur deux maillages. Retrancher à la sortie les chutes signées des courants radio, source et auxiliaire. Pour les traducteurs dont la masse est référencée à U1.41, soustraire la contribution du port buck afin de revenir à U3.8. Sur U81 en maille fine, les coefficients radio et source valent +34,351 et −14,855 mΩ. La source représente le courant dans Lsrc. La répartition instantanée du courant des condensateurs et les autres branches de masse ne sont pas modélisées.
4. La charge auxiliaire fictive peut rester locale à U3 ou se trouver entièrement sur un des quatre chemins testés. Aucun chemin ne reçoit simultanément la charge des autres. Les résultats pour V1 utilisent la matrice H227 comme approximation. Ce rejeu à sens unique ne recalcule ni la régulation ni les inductances mutuelles. Aucune extrapolation à la température ou aux tolérances du composant.

Sur [Direct](Superviseur.csv), le minimum de U81 entre 410 et 799 µs est 3,23647 V au premier échelon de charge, vers 590,711 µs. La garde de 86,47 mV est conditionnelle à ce témoin historique. Les résultats de U56 et U301 sont [séparés](Local.csv). Conserver le [bilan PWM H272](../272-feedback/README.md) et les réserves PFM.

Reproduire dans un environnement jetable à basse priorité avec `python3 cpu.py transfert python3 local.py` suivi des chemins des traces LTspice actives ou des index d’archive correspondants. Le témoin Direct est relu automatiquement. Les fenêtres supplémentaires s’ajoutent après acquisition. Le premier essai exploratoire a utilisé la masse U1.41 directement pour les traducteurs. La correction vers U3.8 précède tous les tableaux conservés. [AMDEC](AMDEC.csv) et [journal CPU](ChargeCPU.csv).

### Lecture après libération de PG

À 596,248 µs de trace acquise, RetourH227 donne 440,971 µs au premier passage de PG à 2 V, soit environ 39,73 µs après le dernier franchissement montant de 3,15 V estimé sur U81 pendant la rampe. Cette date de PG provient du modèle réduit avec R11 seule. Elle ne modélise ni le nœud partagé avec U56 ni la temporisation de U81. La reconstruction locale entre 410 et 450 µs donne au moins 3,3863 V sur U81. La tension simulée de U4 culmine à 3,43755 V pendant ce même intervalle. Entre 450 et 550 µs, la charge de test reste à zéro. Le courant de source quasi nul du modèle ne convient pas à l’estimation de la veille réelle.

### Courants pendant les deux premières montées de charge

Le [banc corrigé](../271-banc/RetourH227.cir) fait monter la charge radio de 0 à 95 mA de 550 à 555 µs puis de 95 à 355 mA de 600 à 600,1 µs. La charge auxiliaire augmente simultanément de 0 à 100 mA puis à 120 mA. Les valeurs du tableau sont obtenues sur les fenêtres closes de la trace acquise jusqu’à 606,072 µs.

| Banc | Intervalle µs | Liaison max | Liaison efficace | Pertes résistives moyennes | Minimum estimé U81 |
|---|---:|---:|---:|---:|---:|
| Direct | 550–600 | 145,48 mA | 78,37 mA | 1,081 mW | 3,23647 V |
| RetourH227 | 550–600 | 150,30 mA | 79,04 mA | 0,717 mW | 3,23647 V |
| Direct | 600–603 | 358,87 mA | 289,87 mA | 14,792 mW | 3,27818 V |
| RetourH227 | 600–603 | 375,44 mA | 314,74 mA | 11,369 mW | 3,27669 V |

Le bilan de cuivre de la liaison doit donc inclure au minimum la pointe simulée de 375,44 mA sur ce profil, soit 20,44 mA au-dessus du seul courant de charge. La recharge des condensateurs et la réponse du convertisseur interviennent dans la différence. Les pertes de l’ancien banc sont surestimées malgré une crête inférieure. Le résidu moyen de charge à la radio sur 600–603 µs est de −1,14 µA. Aucune durée répétitive, température limite ni marge en régime prolongé ne découle de ces trois premières microsecondes.
