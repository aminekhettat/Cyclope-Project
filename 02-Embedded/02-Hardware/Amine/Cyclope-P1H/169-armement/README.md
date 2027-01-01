# H169 · Perte d’un rail pendant l’armement vidéo

## Question

[H168](../168-rearmement/README.md) suppose que le banc contrôle les rails même pendant les étapes bloquantes. La routine [H113](../113-temporisation/depart.hpp) interroge la validité avant et après chaque étape. Une de ces étapes demande 32 ms au niveau bas, une autre conserve la confirmation pendant 31 à 35 ms. Que se passe-t-il si une alimentation disparaît puis revient avant la fin d’une attente ?

## Banc électrique

Le [générateur](generer.py) part du [modèle multicouche H164](../164-diodes/R164.cir). Il conserve le cuivre chaud, la boucle de nappe à 94,144 mΩ, les charges fictives du profil Fiche et le modèle TI du TLV75515P. Les deux sorties de l’AXP sont imposées à 2,8 V. Les résistances hautes des deux ponts passent à 24,9 kΩ selon H165. Les interrupteurs IO et AV sont des approximations comportementales à 175 mΩ, avec décharge de 150 Ω. Les broches vidéo, les parasites de nappe, les rebonds du connecteur et l’inertie de l’acquisition sont absents.

IO est demandé à 3 ms, AV à 9 ms et le cœur à 15 ms. À partir de 20,5 ms le banc applique la charge fictive. Trois interruptions de commande espacées de 1 ms sont imposées en boucle ouverte, front de 1 µs compris dans chaque impulsion. Les commandes des autres voies sont maintenues pour l’observation. Les remontées rapides IO et AV sont celles de la source comportementale forcée, sans nouvelle rampe de démarrage de 2 ms. Le comportement d’un composant physique peut donc être très différent.

Ne jamais exécuter ce profil sur le produit. L’essai cherche un contre-exemple à la surveillance intermittente. Il ne prescrit pas la poursuite d’une séquence après une panne. Les cas à tension basse restent ceux de [H164](../164-diodes/README.md).

## Méthode de rejeu sur hôte

Le [lecteur](lecture.py) contrôle l’empreinte de chaque circuit et recherche les premiers franchissements des seuils bas avec garde de 5 mV. Il compare deux pas maximaux de calcul puis conserve les microsecondes entières situées strictement entre les deux franchissements du banc fin. Les calculs LTspice sont en temps adaptatif. Le réglage indiqué est un plafond de pas, pas la période de lecture d’un ADC.

Le [test](controle.cpp) place séparément chacune de ces trois fenêtres à son instant numérique dans une exécution synthétique de H113, pendant l’attente de 32 ms. Cette superposition déplace le défaut dans la chronologie d’armement. Elle conserve sa durée au seuil, sans reproduire la forme d’onde complète ou la charge réelle de cette étape. Les trois modes comparés sont les suivants.

1. Un relevé aux seules frontières d’étapes.
2. Des relevés périodiques instantanés pendant les attentes. Chaque microseconde de décalage initial est examinée pour chaque période. Le rail sous le seuil est représenté par une valeur invalide. Les deux ADC amont restent volontairement à 802 mV pour isoler l’utilité de la preuve aval.
3. Un signal idéal d’alerte immédiate au franchissement, sans délai, hystérésis ni seuil minimal de durée. Ce témoin chiffre la limite d’une détection parfaite. Il ne représente aucun composant choisi.

La [surveillance de banc](vigie.hpp) conserve le premier défaut. Un bon relevé ultérieur ne l’efface pas. Une génération incorrecte, une erreur de temps, un défaut de qualification, une tension hors fenêtre ou une alerte imposent l’interdiction. La simulation sérialise les événements. Elle ne démontre ni concurrence sûre entre interruptions et tâches, ni latence de lecture réelle, ni exécution sur le S3. Le délai de réaction calculé s’arrête à la détection. Les coupures sont demandées sans modéliser leurs temps physiques.

## Résultats et décision

**Ne pas autoriser la vidéo sur deux lectures encadrant une attente.** Chacun des trois défauts simulés disparaît avant la fin de l’étape. Une lecture valide après le défaut n’établit pas la continuité de la séquence.

| Voie | Commande interrompue | Minimum simulé | Temps sous le seuil avec garde | Décalages manqués à 100 µs | À 250 µs |
|---|---:|---:|---:|---:|---:|
| IO | 20 µs | 2,377 V | 17,79 µs | 82 sur 100 | 232 sur 250 |
| Analogique | 60 µs | 1,636 V | 55,14 µs | 45 sur 100 | 195 sur 250 |
| Cœur | 120 µs | 0,0025 V | 121,69 µs | 0 sur 100 | 128 sur 250 |

Les [deux extractions](Fenetres.csv) donnent moins de 0,13 µs d’écart sur chaque instant de franchissement. Le décompte discret de l’IO varie d’une phase selon le pas. Avec un décalage continu, la [fraction de phase manquée](Sensibilite.csv) à période de 100 µs est de 82,21 % sur IO et 44,86 % sur AV pour le pas fin. Ce ne sont pas des taux de panne du produit. Le [rejeu](Phases.csv) utilise les indices 0, 1, 2 pour IO, AV et cœur. À 10 µs les trois fenêtres sont vues à chaque phase testée. Ce résultat ne garantit ni ce débit sur la carte ni la détection de coupures plus courtes.

Dans le [journal fin](Fin.txt), les entrées amont descendent ponctuellement à 0,768 V et 0,714 V sur la fenêtre complète. Les minima ne prouvent pas que l’ADC fournit une alerte avant la sous-tension. Les formes d’onde amont ne sont pas rejouées par le banc de détection aval. La mesure du cœur manque toujours sur la carte.

### Suite recommandée

- Garder 250 µs comme limite de péremption de la donnée dans le modèle H168. Cette durée ne constitue pas un délai de protection suffisant. Confirmer sur fiche et par essais la profondeur et la durée minimales d’une coupure qui impose une nouvelle séquence.
- Comparer le temps de détection, la propagation de l’inhibition et la décharge physique à ces limites. Si une alerte indépendante est retenue, sa mémoire doit survivre au retour du rail et toute erreur doit annuler l’armement en cours. L’autorisation du propriétaire reste nécessaire avant ajout matériel.
- Le retour à une tension valide ne doit pas effacer l’erreur. Prévoir un retour au repos contrôlé avant nouvelle demande. Les 12 injections complémentaires dans le test C++ vérifient notamment qu’un relevé de nouveau correct ne réarme pas le modèle après défaut.
- [AMDEC](AMDEC.csv) ouverte. Aucune modification du schéma ni du PCB. Les preuves KiCad de H164 et H165 ne valident pas la surveillance dynamique.

### Reproduire

Sous jetable.py à priorité basse, exécuter `bash suite.sh` dans ce dossier. Le lanceur conserve les deux journaux [1 µs](Armement.txt) et [0,25 µs](Fin.txt) et vérifie leur empreinte avant réutilisation. Les [admissions CPU](ChargeCPU.csv) et le [contrôle d’affinité LTspice](Affinite.csv) sont séparés. Les exécutables et les formes d’onde brutes sont temporaires. Seules les mesures extraites, les circuits et les scripts sont conservés.
