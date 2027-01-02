# H339 · Séquence de la caméra sur le cuivre de H333

Le banc applique des commandes en boucle ouverte à trois alimentations. Les mesures comparent la tension à la masse locale de chaque charge. Les ponts amont de 10 kΩ sont ceux de la [nomenclature H338](../338-ensemble/BOM.csv). Les [matrices H334](../334-cuivre/README.md) alimentent le calcul à 70 °C sous hypothèse J. Les ports de retour radio et LDO sont ramenés à la référence AXP avant inversion. La matrice doit être définie positive et son inverse vérifié. Chaque conducteur numérique de la nappe vaut 23,537 mΩ à chaud. Le retour est commun à DOVDD et DVDD.

Les scénarios testent le séquencement historique de [H157](../157-camera/README.md), aux charges de banc de 6, 28 et 64 mA, avec 18 mA de logique sur DOVDD. Le cas Centre fixe les sorties PMIC à 2,8 V, Bas à 2,716 V. Les deux autres scénarios injectent soit une ouverture de U151, soit un arrêt simultané. Bas et Reset ajoutent 1 µF par rail sur la nappe. Bas double la résistance de décharge supposée de 150 Ω. Les délais de montée sont comptés depuis le départ du banc. Les délais de descente sont relatifs à la commande propre au rail.

Le modèle constructeur du TLV75515P est contrôlé par empreinte. Les interrupteurs à 175 mΩ, les pentes et la diode sont des modèles simplifiés. Le convertisseur est représenté par une source et des courants de retour imposés. Les sources de retour pack et buck passent respectivement de 120 à 270 mA et de 115 à 215 mA. Ce scénario ne traite ni la régulation interne de l’AXP, ni les appels de courant réels pendant le démarrage, ni la conduction parasite par les E/S du capteur. La poursuite des commandes après l’ouverture est volontaire pour tester la détection. Elle est à proscrire sur le produit.

Exécuter `bash recalcul.sh` dans un environnement jetable avec LTspice et la garde CPU. La génération vérifie l’empreinte de H333. Le lanceur conserve les journaux liés aux netlists par SHA-256. Le lecteur vérifie l’ordre des événements et l’injection. Aucun essai physique.

## Résultats LTspice 26.2.1

Les [quatre exécutions](339-sequence.txt) ont terminé et le [dépouillement](Sequence.csv) contrôle 12 résultats de rails. Les seuils de travail sont 2,705 V sur DOVDD, 2,605 V sur AVDD et 1,430 V sur DVDD. Les minima sont pris de 14,01 à 15 ms sur charge fictive, sans accès au capteur.

| Cas | Minimum IO | Minimum analogique | Minimum cœur | Temps après l’ordre de coupure propre à chaque rail pour passer sous 95 mV, dans l’ordre IO / analogique / cœur |
|---|---:|---:|---:|---|
| [Centre](Centre.txt) | 2,78618 V | 2,77841 V | 1,47434 V | 706 / 559 / 365 µs |
| [Bas](Bas.txt) | 2,70217 V | 2,69443 V | 1,47420 V | 2 010 / 2 109 / 696 µs |
| [U151 ouvert](Ouvert.txt) | −1,87 mV | 2,77884 V | 1,47450 V | IO absent / 559 / 365 µs |
| [Arrêt simultané](Reset.txt) | 2,78617 V | 2,77843 V | 1,47420 V | 1 148 / 1 066 / 696 µs |

1. **Démarrage.** Dans le cas Centre, franchissements à 4,934 ms, 10,861 ms et 13,390 ms dans l’ordre IO, analogique, cœur. Les pentes sont imposées pour les deux premières voies. Le cas Bas respecte l’ordre à faible charge et perd 2,83 mV face à la cible IO sous charge. L’ordre ne prouve pas la stabilité.
2. **Arrêt.** Le cas Bas laisse 96,55 mV sur IO et 112,98 mV sur AV au début de la fenêtre située 2 ms après chaque coupure. AV franchit 95 mV environ 109 µs après le début de la coupure IO. Deux millisecondes fixes ne suffisent donc pas à garantir la décharge au niveau de travail. Qualifier la décharge de chaque rail avant la transition suivante et maintenir l’interdiction de redémarrage sur expiration.
3. **Défaut injecté.** L’ADC IO avant fermeture indique 1,40001 V dans les deux cas Centre et Ouvert. Sous charge, 1,39706 V et 1,40020 V respectivement. L’aval est pratiquement à zéro avec U151 ouvert. La valeur légèrement négative provient de la référence de masse distante du modèle. La vérification amont ne peut pas donner l’autorisation d’activer AVDD. Il faut une vérification aval indépendante, ou un dispositif offrant une preuve équivalente, puis une protection du cœur contre une défaillance de U153. Évaluer les retours hors alimentation et la couverture des défauts fugitifs avant de modifier le schéma.
4. **Logiciel.** Ce banc de puissance écourte la chronologie pour tester l’alimentation. La charge à 14 ms ne représente pas une autorisation d’acquisition vidéo. La [figure 2-6 et le §2.4.2 OV3660](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf#page=27) demandent une stabilisation successive IO, analogique, cœur et des temps de montée inférieurs à 5 ms. Attendre au moins 5 ms après stabilisation du cœur avant de relâcher PWDN, puis au moins 1 ms avant RESETB haut. Imposer au moins 2 ms d’horloge et attendre 20 ms après la libération du reset pour l’initialisation SCCB. Reprendre [H113](../113-temporisation/depart.hpp) et [H277](../277-rearmement/README.md) avec surveillance continue. À l’arrêt, inhiber l’acquisition, maintenir RESETB bas et arrêter XCLK avant de couper le cœur.

[AMDEC](AMDEC.csv) · [Contrôle CPU](ChargeCPU.csv) · [Affinité](Affinite.csv).
