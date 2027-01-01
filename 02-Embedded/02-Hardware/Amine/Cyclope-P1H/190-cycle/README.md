# H190 · Du bouton à l’arrêt de la caméra

**Un arrêt signalé en défaut peut laisser un rail actif.** Dans les [35 cycles simulés](Cycles.csv), le témoin nominal termine ses trois coupures. Les 34 défauts conduisent au refus de confirmer l’arrêt. Trois laissent une commande active dans le modèle. Aucun cycle ne réactive les rails lors des trois événements USB qui suivent.

| Défaut injecté | Cas | Effet observé sur le banc |
|---|---:|---|
| Alerte mémorisée à chaque étape H113 | 16 | Armement refusé et coupure de secours demandée |
| Échec de chaque ordre H105 | 14 | Arrêt non confirmé. Les échecs des ordres 8, 10 et 12 laissent respectivement DVDD, AVDD ou DOVDD commandé |
| Remontée après décharge | 3 | Mesure refusée sur chacune des voies |
| Mesures absentes | 1 | Les trois demandes de coupure sont émises malgré l’échec |

## Portée

Le [banc C++17](essais.cpp) relie le geste B1 de H168, la datation de H189, l’armement H113 et sa vigie H169, puis les confirmations H172 lors des commandes H105. Il commence par une mise au repos de secours, puis simule trois branchements USB, un geste long avec relâchement, les trois activations, un second appui long si la caméra démarre et enfin trois événements USB. Les six commandes de coupure du CSV incluent les trois de l’initialisation. Le masque final utilise les poids 1 pour IO, 2 pour analogique et 4 pour cœur. Un champ d’injection à −1 est inactif.

Le test représente la montée par un niveau nominal dès la première lecture après activation. Pour l’arrêt, il transforme les durées [H171 Nappe](../171-decharge/README.md) en transitions idéales, puis lit toutes les 200 µs. La vigie d’armement reçoit des relevés toutes les 100 µs. Ce modèle vérifie la logique des commandes. Il ne valide ni une mesure physique, ni les temps de réponse matériels, ni la persistance du défaut après coupure de la batterie. Les événements USB ne modélisent pas les impulsions électriques au branchement. Le chemin de réveil réel de l’AXP reste à qualifier.

Les deux méthodes ajoutées à l’[adaptateur H189](../189-dates/dates.hpp) transmettent directement les ordres d’armement et d’arrêt au séquenceur H168. Aucun firmware produit modifié. Rejouer sous jetable.py à priorité basse avec `bash suite.sh`. Le [journal](ChargeCPU.csv) montre une attente avant compilation et un échantillon de fin à 76,47 % sur les 32 ms du test déjà terminé. [AMDEC](AMDEC.csv).
