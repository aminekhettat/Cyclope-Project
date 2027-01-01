# H96 · Empêcher la reprise après une perte d’alimentation caméra

**Décision.** Conserver la porte active de H60 et le contrôle analogique. Écarter la porte Schmitt seule comme protection des alimentations. Le banc détecte une disparition totale avec V33 maintenu, mais les quatre creux à 2,55 V passent sans inhibition. Aucun composant ajouté à la carte.

[Exigences](exigences.md) · [AMDEC](AMDEC.csv) · [Scénarios](reprise.csv) · [Chronométrage](temps.csv) · [Retours](injection.csv) · [Prix](budget.csv)

## 1. Réutilisation des deux bascules

Sur [H60](../60-autorisation/README.md), les deux entrées CLR de U601 sont commandées par EN du cœur. Si seul DOVDD disparaît, le registre reste armé. Pour l’essai H96, alimenter le détecteur par V33. La première porte combine les prises de tension IO et analogique du côté caméra de J2. La seconde combine ce résultat avec EN et commande les deux CLR actifs bas. Fixer les entrées inutilisées à zéro. Conserver les deux bascules, le transistor KILL et la commande PWDN. Ne pas ajouter de verrou produit.

Le [74LVC1G11 de Nexperia](https://assets.nexperia.com/documents/data-sheet/74LVC1G11.pdf) combine les trois entrées dans un seul boîtier. Son tableau des conditions recommandées limite pourtant la transition à 10 ns/V sous 3,3 V. Les rampes complètes étudiées ici prennent 3 467 à 3 682 ns/V. Le [74AUP1G11](https://assets.nexperia.com/documents/data-sheet/74AUP1G11.pdf) limite la transition à 200 ns/V. Les deux sont écartés pour une lecture directe de ces rails.

Le [SN74HCS08 de TI](https://www.ti.com/lit/ds/symlink/sn74hcs08.pdf) accepte des fronts lents. La table 5.5 spécifie des seuils à 2, 4,5 et 6 V. Les valeurs du banc à 3,3 V sont des hypothèses de sensibilité reprises de H60. Les deux portes utilisent chacune un retard d’étude de 36 ns, correspondant au maximum publié à 2 V. Les [bascules SN74HCS74](https://www.ti.com/lit/ds/symlink/sn74hcs74.pdf) sont modélisées à 40 ns. Ces délais ne constituent pas une garantie à la tension réelle.

## 2. Essai sous ordre maintenu

[Banc LTspice 26.2.1](ensembleH96.cir) · [Journal](ensembleH96.log). Le modèle H60 est repris avec quatre rappels cibles H93, seuls RESETB et PWDN étant représentés sur ce banc à 1 515 Ω chacun. GPIO12 est relâché, GPIO13 maintenu bas, GPIO11 maintenu haut pour rendre visible l’autorisation. Le deuxième front de GPIO38 reste haut jusqu’à 34 µs. Les délais de démarrage sont comprimés pour tester la logique indépendamment de la capture. L’alimentation chute entre 5 et 15 µs puis revient entre 22 et 32 µs. Après le retour de tension, observer RUN, RESETB, PWDN et XCLK avant le premier nouveau front à 35 µs et le second à 37 µs.

|Configuration|Événement|Inhibitions observées avant nouvel ordre|
|---|---|---:|
|H60|Perte totale IO ou AV|0/4|
|Deux portes HCS|Perte totale IO ou AV|4/4|
|Deux portes HCS|Creux IO ou AV à 2,55 V|0/4|
|Deux portes HCS|Creux IO ou AV à 0,95 V|2/4|
|Deux montages|Retrait de EN, six témoins dont deux répétitions|6/6|

Les 22 scénarios incluent deux coins combinés. Les niveaux de départ sont 2,716 et 2,884 V, les seuils descendants 1,24 et 0,69 V. À 0,95 V, la réponse dépend du coin. Les cas de perte totale détectés montrent un RUN bas et un RESETB inférieur à 3 mV après le retour. Le premier nouveau front réactive RUN, le deuxième relâche RESETB. **Deux parasites suffisent donc encore à réarmer le banc.** Le séquenceur ne vérifie pas le délai entre ces fronts. Une chute du cœur réel avec EN maintenu haut demeure invisible.

Dans les quatre pertes complètes surveillées, le franchissement de RUN à 1,65 V suit celui de la limite locale de 2,70 V en IO ou 2,60 V en analogique de **5,119 à 7,092 µs**. Le calcul de pente ajoute 112 ns au temps nécessaire pour aller de la limite au seuil descendant. Écart maximal de 10,46 ns avec les traces. Une perte complète détectée tardivement ne garantit pas la chronologie d’arrêt du capteur.

## 3. Pourquoi ne pas monter cette porte

Les entrées HCS08 sont prévues de 0 à VCC. La fiche signale un chemin de limitation au-delà de VCC + 0,5 V. Un rail IO ou AV maintenu alors que V33 tombe crée un nouveau chemin d’injection. Les 20 mA absolus indiqués pour le courant de limitation ne constituent pas un courant d’utilisation autorisé.

[Simulation d’injection](injectionH96.cir) · [Journal](injectionH96.log). Deux sources à 2,884 V, chute de diode supposée de 0,3 V, deux résistances identiques, V33 initialement à zéro sur 16 µF. Avec 4,7 kΩ par prise et 100 kΩ de charge résiduelle, le modèle donne 1,10 mA initialement et 2,36 V après 100 ms. Avec 47 kΩ par prise, il reste 0,586 V après 100 ms et la constante de temps de chaque entrée à 5 pF passe à 235 ns. Ce sont des sensibilités à chute fixe sans charge active. Les résistances ne rendent pas le fonctionnement hors alimentation conforme.

Les [prix JLCPCB](catalogue.csv) comprennent une porte, deux résistances de 4,7 kΩ et un découplage 100 nF. Le [DYYR](https://jlcpcb.com/partdetail/C5217079) ajoute quatre poses et 0,096 à 0,180 USD. La version [BQAR](https://jlcpcb.com/partdetail/C5217078) ajoute 0,143 à 0,277 USD. Le [HCS11](https://jlcpcb.com/partdetail/C4471174) reste une comparaison de prix. Aucun gain de délai logique ne résout le seuil trop bas. Aucune implantation KiCad de cette hypothèse rejetée.

## 4. Allocation et reproduction

- CYCLOPE_GEN3_HW. Exiger une voie de défaut indépendante, avec marge de détection démontrée avant la perte de régulation et comportement caractérisé sur rail absent. Conserver le contrôle ADC en amont et en aval. Reprendre le budget H60 avec les charges de H94 et H95.
- CYCLOPE_GEN3_ESP32CAMSW. Lors d’un défaut, interdire les nouveaux fronts, maintenir les lignes au repos selon H93 et faire remonter le diagnostic. Refaire le contrôle complet des rails et des temporisations avant un nouvel armement autorisé. Tester séparément les fautes qui bloquent le logiciel.
- Sur module instrumenté, relever EN, V33, IO, AV, cœur, RUN, PWDN, RESETB et XCLK avec entrée maintenue, défaut bref, perte lente et rebond. Mesurer aussi la fuite vers V33 hors tension.

Exécuter generer.py et injection.py, puis les circuits ensembleH96 et injectionH96 sous LTspice. Exécuter controle.py avec les deux journaux puis temps.py avec le chemin du RAW ensembleH96. Les modèles MOS de niveau 1 génèrent des avertissements de géométrie. Le premier balayage perteH96 a terminé la première trace puis a cessé de livrer des cas à la rédaction. Le banc simultané inclut les 18 mêmes conditions et quatre creux intermédiaires. Aucun verdict ne dépend du balayage incomplet.
