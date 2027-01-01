# H214 · Conserver la date de conversion lors du passage en vidéo

**Défaut reproduit sur banc hôte.** À la fin de l’armement, [H168](../168-rearmement/rails.hpp) remplace la date de la dernière mesure par l’heure de fin de la séquence. Avec la [surveillance H212](../212-continuite/README.md), cette mesure peut déjà avoir 250 µs. Une seconde fenêtre de 250 µs s’ouvre donc en vidéo. À la limite, 500 µs séparent deux conversions acceptées.

La [copie H214](relais.hpp) initialise le contrôle d’armement à la dernière conversion reçue pendant le démarrage. Elle conserve ensuite la date de conversion obtenue par H212 et utilise la fin de l’appel uniquement pour contrôler l’ordre chronologique. Les appels doivent rester sérialisés. La date de départ vient du banc et ne peut plus être fournie par le demandeur.

## Vérification

Les [4 800 essais](Relais.csv) croisent huit âges de la mesure de 0 à 250 µs, 300 délais de 1 à 300 µs et deux actions, une vérification périodique ou une nouvelle acquisition. Chaque essai passe par les trois rails et un armement simulé de 94 001 µs. Le [test](essais.cpp) impose la même date finale aux deux variantes. Le critère est la somme de l’âge et du délai, au plus 250 µs.

- Avant correction, 2 000 cas conservent la vidéo au-delà de la limite.
- Avec H214, 2 000 cas conservent la vidéo dans la limite et les 2 800 autres demandent les trois coupures. Les 4 800 décisions respectent le critère.
- Avec une mesure vieille de 200 µs à la sortie, le prochain contrôle peut survenir 50 µs plus tard. À 51 µs, même une nouvelle acquisition conforme ne peut effacer le trou de surveillance.

Les données sont simulées, avec une date exacte et un temps de lecture nul. Le banc ne prouve ni le temps de conversion du matériel, ni la validité des trois tensions, ni l’efficacité de la coupure. La durée de 94 001 µs est une hypothèse de test. Vérifier la cadence réelle, y compris les opérations bloquantes, avant tout transfert.

Sous jetable.py à priorité basse, utiliser `bash suite.sh`. [Journal CPU](ChargeCPU.csv) et [AMDEC](AMDEC.csv).
