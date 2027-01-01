# H172 · Confirmer le repos avant toute nouvelle demande

**Banc hôte uniquement.** [H171](../171-decharge/README.md) montre que deux millisecondes d’attente peuvent être insuffisantes. L’[adaptateur C++](repos.hpp) exécute la séquence réelle du [banc H105](../105-autorisation-video/coupure.hpp) et précise le contrat des trois opérations de mesure. Il ne crée aucune entrée physique et ne commande pas le produit.

1. Après l’ordre de coupure, exiger des mesures différentielles nouvelles, qualifiées, horodatées dans la bonne session, espacées de 250 µs au plus. Contrôler séparément les dates de réception et d’acquisition.
2. Confirmer pendant 500 µs au moins la borne haute de 100 mV, erreur comprise. Pour une erreur déclarée de 5 mV, la lecture doit rester entre −5 et 95 mV. Relire le cœur lors de la coupure analogique et les trois voies lors de la coupure IO. Refuser toute remontée observée après la première lecture basse.
3. Limiter la confirmation à 4 ms par rail. Une absence de données doit provoquer l’échec du pilote sous 250 µs. Une lecture déjà en cours peut terminer après la limite et sera refusée. Les appels de commande et la synchronisation vidéo ne sont pas inclus dans ces durées.
4. Si une étape échoue, H105 poursuit les demandes de coupure suivantes et garde les bits de défaut. Ne pas traiter la fin des commandes comme une autorisation de redémarrer. Le chemin de secours conserve le défaut initial même si toutes les mesures passent.

## Essais

Les [36 séquences normales](Temps.csv) durent de 3,275 à 7,600 ms hors commandes et vidéo. Les scénarios RC utilisent les capacités carte de H171, puis 1 µF de plus par voie avec décharges IO et AV à 300 Ω. Le calcul part de 1,575 et 2,884 V, sans aide des charges. Six périodes de lecture et trois biais sont imposés. Ces essais ne rejouent pas les formes d’onde LTspice. Les durées de qualification restent des hypothèses à valider.

Les [assertions](essais.cpp) couvrent aussi six rails bloqués en arrêt normal ou de secours, une remontée du cœur pendant la dernière phase, quatorze anomalies de lecture, quatre cas limites de temps et une coupure de secours sans anomalie de mesure. Compilation C++17 avec avertissements bloquants et contrôle des comportements indéfinis. Rejouer `bash suite.sh` sous jetable.py à priorité basse. Le [journal](ChargeCPU.csv) indique un pic global de 71,429 % sur les 8 ms de fin du premier essai déjà terminé. La nouvelle exécution après extension des tests a été admise à 12,626 % avec 25 points réservés et termine à 40 %.

## Limites de sécurité

Les lectures sont fournies par le banc. Sur H164 et H165, les deux ADC amont ne satisfont pas ce contrat. Une anomalie brève entre deux lectures reste invisible sans alerte mémorisée comme en [H169](../169-armement/README.md). Le cas ESP_EN bas impose les trois coupures indépendamment du programme. Ni les délais maximums tolérés par le module, ni le temps de réponse d’un pilote embarqué, ni une protection autonome ne sont démontrés. [AMDEC](AMDEC.csv) ouverte. Aucun changement de la carte ou du firmware produit.
