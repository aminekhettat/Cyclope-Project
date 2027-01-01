# H168 · Redémarrage de la caméra après reset

**Proposition de banc hôte.** Garder le cuivre H164 et les ponts H165 à l’étude. Aucun changement de schéma, aucun code déployé. Ce banc distingue la commande de marche de l’autorisation électrique de démarrer la caméra.

## Règles à valider

- Après reset, invalider la session précédente. Demander la coupure de secours dans l’ordre cœur, analogique, IO et isoler la caméra. Toute erreur maintient le défaut. La routine ne peut agir qu’après la prise de contrôle du processeur.
- En veille, une alerte USB annule le geste en cours. Une purge doit établir l’absence d’alerte pendante et une touche libre. Exiger ensuite une pression nouvelle, une confirmation de maintien d’au moins 2 s et un relâchement avant 8 s. Le départ au relâchement est une proposition ergonomique. Prévoir une indication non visuelle lorsque le seuil de 2 s est atteint. Évaluer le besoin d’un second geste après perte de contexte avec des utilisateurs.
- En fonctionnement, l’appui long demande l’arrêt dès la confirmation, sans attendre la libération. Un appui bref ne coupe pas la vidéo. Le banc ne gère pas le menu. Le délai de 8 s est un critère logiciel simulé. Le secours réel en cas de CPU bloqué doit être assuré et qualifié sur le PMIC.
- Le premier relevé doit être de la même session, postérieur ou simultané à la demande et disponible sous 250 µs. Les deux valeurs de GPIO2 et GPIO3 sont évaluées par [intervalle](../165-adc/intervalle.hpp) avec le rapport H165. Ne pas employer ce code sur les ponts H164. Les sorties aval exigent toujours trois lectures indépendantes avec leur erreur. Le premier relevé doit donc être disponible sur le banc avant l’ordre. Le délai ne permet pas de lancer à cet instant un filtre lent.
- Le [séquenceur](rails.hpp) reprend H157 en séparant les erreurs ADC amont de celles de SYS et de l’aval. Garder les temporisations de H157, l’armement H113 et les commandes de secours H105. Durant les attentes bloquantes, le banc suppose une surveillance indépendante. Une validation en début et en fin d’attente ne prouve pas l’absence d’une chute entre les deux.

## Hypothèses non démontrées

Le [modèle de geste](geste.hpp) reçoit des événements déjà qualifiés et ordonnés. Il ne faut jamais fabriquer une preuve de fraîcheur en incrémentant un compteur après lecture d’un registre ancien. La qualification de H50 supposait 30 ms de stabilité et 50 ms de libération. Ces durées sont à vérifier dans le pilote. Sur la carte, B1 va sur PWRON, et GPIO1 reçoit IRQ. Comme indiqué en [H51](../51-interruption/README.md), les bits mémorisés seuls ne démontrent ni l’ordre ni l’âge d’une pression et d’un relâchement. En cas d’ambiguïté rester désarmé. L’[adaptateur](reprise.hpp) attend un identifiant neuf à chaque démarrage, une horloge monotone et des appels périodiques indépendants de la réception des données. Il ne prouve ni la persistance du défaut en mémoire, ni la surveillance avant firmware, ni la coupure physique.

La [carte H165](../165-adc/README.md) ne fournit pas les trois retours aval intégrés. Les essais utilisent un banc fictif. La surveillance embarquée reste soumise à arbitrage. Le risque de [retour vers V33](../166-retour-adc/README.md) n’est pas résolu par ce logiciel.

## Résultats du banc

[Essais du geste](essais.cpp) et [résultats](essais.csv). Les 117 649 traces de six événements couvrent les sept symboles avec un espacement imposé de 2,1 s. Les 107 commandes de lancement satisfont les conditions de purge, pression, maintien et relâchement. Aucun lancement ne résulte d’une seule alerte. Ce nombre ne représente pas une probabilité. Les tests de limite, de mémoire et d’ordre sont séparés. Une première version acceptait deux événements au même instant. La version retenue les refuse.

[Essais de séquence](cycles.cpp) et [résultats](cycles.csv). Les 230 cas contrôlent les actions du modèle et la disponibilité de la vidéo après la perturbation.

| Injection | Résultat |
|---|---|
| 180 resets de 0 à 17,9 ms par pas de 100 µs | Aucun réarmement après USB, maintien, libération ou rejeu d’une ancienne session |
| 15 défauts d’acquisition et de rails | Aucune autorisation vidéo |
| 12 erreurs au premier arrêt et 12 erreurs après activation des rails | Inhibition logicielle et conservation des erreurs, même quand une voie simulée reste active |
| 5 silences ou relevés périmés | Aucun départ |
| 2 essais d’armement | Un cycle normal avec arrêt et un refus |
| 4 reprises après vidéo | Trois refus à 96 mV résiduels avec 5 mV d’incertitude et une reprise après nouvelle pression qualifiée |

Une commande de coupure peut échouer physiquement. La trace confirme les demandes sur les trois voies, sans établir leur exécution. Le [registre des risques](AMDEC.csv) complète H167.

Pour reproduire, depuis ce répertoire exécuter `bash suite.sh` sous jetable.py à priorité basse. Chaque compilation et chaque essai passent par le [contrôle CPU](ChargeCPU.csv). Le script remplace chaque fichier de résultats uniquement après succès de l’exécutable correspondant. Compilation C++17 avec détection des comportements indéfinis et avertissements traités en erreurs.
