# H210 · Contrôler chaque attente avant le passage en vidéo

**Le contrôle de durée totale ne suffit pas quand une étape signale à tort sa réussite.** Le [départ H113](../113-temporisation/depart.hpp) vérifie certaines mesures, dont la confirmation de 31 à 35 ms. Le [séquenceur](../168-rearmement/rails.hpp) impose aussi une durée globale de 57 ms. Les étapes nommées pour la stabilisation du cœur, l’attente après lancement de XCLK et le maintien après RESETB peuvent encore renvoyer vrai sans avoir attendu.

Le banc force les durées des autres étapes, dont 32 et 33 ms. Même avec les trois attentes à zéro, le total dépasse 57 ms. Dans cet essai, le passage en vidéo est autorisé par H209. Cela démontre une limite de l’interface de test. Aucune anomalie sur le firmware de production n’est déduite.

## Proposition sur copie

L’[adaptateur](attente.hpp) mesure la durée de chaque appel avec une horloge monotone. Il demande 5 ms pour la stabilisation du cœur, 2 ms après la commande de XCLK et 20 ms après confirmation du reset haut. Ces durées proviennent des noms d’étapes H113 et constituent ici une interprétation conservatrice, sans créditer les temps déjà écoulés dans d’autres appels. Un délai de 2 ms ne prouve pas l’antériorité électrique de PWDN ni la présence de XCLK.

Les [64 essais](Attentes.csv) combinent zéro, le minimum moins une microseconde, le minimum et le minimum plus une microseconde pour chaque étape. Le [banc](essais.cpp) passe effectivement par les trois commandes de rail puis par l’armement H209.

| Comportement | H209 | H209 avec H210 |
|---|---:|---:|
| Cas conformes autorisés | 8 | 8 |
| Cas trop courts autorisés | 56 | 0 |
| Refus avec coupure cœur, analogique, IO et rejet du réarmement immédiat | 0 | 56 |

Une tâche bloquée ne rend pas la main au contrôle de fin d’appel. Une tension peut aussi disparaître et revenir pendant l’attente, comme en [H169](../169-armement/README.md). La vérification par lecture en fin d’étape ne couvre pas ces pannes. Vérifier la validité continue et les fronts réels avant intégration. L’erreur de mesure de l’horloge et son pas sont nuls dans le banc.

Reproduction sous jetable.py à priorité basse avec `bash suite.sh`. [Journal CPU](ChargeCPU.csv) et [AMDEC](AMDEC.csv).
