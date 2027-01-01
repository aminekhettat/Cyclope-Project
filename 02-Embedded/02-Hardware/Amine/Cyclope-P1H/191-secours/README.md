# H191 · Quelles coupures restent disponibles en cas de panne ?

**La carte ne possède pas de seconde commande indépendante du cœur DVDD permettant de garder le WROOM alimenté si la sortie EN_CORE reste forcée haute ou si U153 reste passant.** La détection d’un défaut et la suppression du chemin d’alimentation sont deux exigences distinctes. Un superviseur agissant uniquement sur les mêmes entrées ne traiterait pas un passage permanent du composant de puissance.

## Vérification de la carte

Le [script](secours.py) extrait [59 raccordements](Chemins.csv) depuis une copie temporaire de [H182](../182-couloir/Couloir/Cyclope.kicad_pcb) et les recoupe avec les [connexions H154](../154-chgled/connexions.csv).

- Les GPIO39, 40 et 41 demandent DOVDD, AVDD et DVDD. Les trois portes de U301 combinent ces demandes avec ESP_EN. Le superviseur U81 commande ESP_EN. Son entrée MR reçoit PG_MR de U3 et U56. Le WROOM ne dispose pas ici d’un GPIO distinct pour maintenir son propre reset.
- Les voies IO et analogique proviennent des sorties ALDO1 et ALDO2 de U1 puis des interrupteurs U151 et U152. La coupure amont par l’AXP est une option conditionnelle. Elle exige un processeur opérationnel, un bus disponible, une commande acceptée et une mesure de la décharge réelle. Une perte de VIN peut modifier la décharge des TPS comme en [H171](../171-decharge/README.md).
- Le cœur provient de V33 via D481 et U153. V33 alimente également U4 et U301. Couper V33 affecte toute la logique. Il faut d’abord démontrer un état sûr pendant cette perte, le maintien en charge seule et l’absence de redémarrage au retour de source.

## Injection logique

Les [192 états](Cas.csv) partent des trois commandes non appliquées du [cycle H190](../190-cycle/README.md). Pour chaque rail, quatre défauts sont croisés avec les seize combinaisons de nouvelle commande basse, reset externe, demande ALDO et disponibilité du bus. Un ESP_EN bas interdit une nouvelle écriture par le WROOM. Le modèle garde initialement les sources actives. Les autres voies sont supposées coupées.

| Défaut permanent sauf indication contraire | Commande basse répétée | ESP_EN maintenu bas | Retrait de la source amont |
|---|---|---|---|
| Premier ordre perdu, transitoire | efficace | efficace | conditionnel sur IO et AV |
| REQ forcée haute | insuffisante | efficace sur la porte tant que le reset est présent | conditionnel sur IO et AV |
| EN forcée haute après U301 | insuffisante | insuffisant | conditionnel sur IO et AV |
| Passage permanent de l’étage de puissance | insuffisante | insuffisant | conditionnel sur IO et AV |

Ces résultats suivent la topologie modélisée. Ils ne démontrent ni la disparition de la tension, ni la tenue en court-circuit, ni l’absence d’injection par les signaux. Le modèle ne simule pas la conduction interne d’un régulateur défaillant. Aucun registre AXP n’est modifié.

## Suite

Étudier sur banc une nouvelle écriture basse bornée pour un ordre perdu. Conserver le défaut initial même si le second ordre réussit. Interdire toute nouvelle activation sur simple retour USB. Pour les défauts persistants, l’action sur une voie indépendante reste à arbitrer avant tout changement d’architecture. [AMDEC](AMDEC.csv). Rejouer sous jetable.py à priorité basse avec `python3 cpu.py secours python3 secours.py`. [Journal CPU](ChargeCPU.csv).
