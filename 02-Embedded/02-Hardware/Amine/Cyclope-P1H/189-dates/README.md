# H189 · Dater la commande réelle de chaque alimentation

Le [séquenceur H168](../168-rearmement/rails.hpp) démarre son délai à la date de la conversion ayant autorisé la commande. Si la sortie commute après cette date, le délai réel entre deux autorisations peut devenir inférieur à la cible de 6 ms du [banc H157](../157-camera/README.md). C’est un problème du banc logiciel, sans preuve de défaillance du capteur.

## Contre-exemple et correction

Avec 225 µs de délai pour activer DOVDD puis une réponse immédiate pour AVDD, les commandes effectives se suivent à 5 775 µs. L’[adaptateur expérimental](dates.hpp) date le début de l’étape à la fin de la commande et rejette une conversion antérieure ou simultanée. Il conserve la datation de l’acquisition pour la fraîcheur. Une fin de commande tardive provoque la coupure de secours, même si la sortie a déjà commuté. Cet essai ne prouve pas la date du front électrique sur le capteur.

- [1 000 triplets](Temps.csv) de délais indépendants de 0 à 225 µs par pas de 25 µs, acquisition toutes les 250 µs et tension nominale dès la première lecture après activation. Sur H168, 780 triplets réduisent au moins un intervalle sous 6 ms. H189 respecte les deux intervalles sur les 1 000 triplets. Ce décompte ne donne pas une fréquence de panne.
- Cinq défauts de chronologie entraînent chacun trois demandes de coupure et aucune nouvelle activation. Il reste à qualifier la durée des appels bloquants et le secours autonome.
- H168 reçoit IO, analogique, cœur. [H172](../172-repos/repos.hpp) reçoit cœur, analogique, IO. Une structure nommée réalise les deux conversions. Les huit combinaisons de rails présents ou absents sont contrôlées aux trois étapes de l’arrêt. Cette précaution vise leur intégration future.

## Reproduction

Dans ce dossier, sous jetable.py à priorité basse, utiliser `bash suite.sh`. Le [test C++17](essais.cpp) réutilise H168 et H172, avec contrôle des comportements indéfinis. [Journal CPU](ChargeCPU.csv) et [AMDEC](AMDEC.csv). Banc hôte uniquement. Aucune modification du matériel, des sources antérieures ou du firmware produit.
