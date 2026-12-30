# Cyclope · Dossier de revue P1G

Commencer par **Cyclope-P1G.pdf** puis **AMDEC.pdf**. Les versions HTML peuvent être régénérées avec edition.py. Les tableaux CSV sont en UTF-8 avec séparateur point-virgule et décimales au point.

## Retrouver la preuve

- **Mesures/CycleV.csv** associe les 27 obligations antérieures à des essais et aux modèles partiels par service. **Fonctions.md** définit les extensions. Les nouveaux essais mécaniques figurent dans **Mecanique.md**.
- **Mesures/Priorites.csv** réunit 26 modes R3 et 22 scénarios complémentaires. Pour les contrôles et les cibles, ouvrir Entrees/03-AMDEC.csv, Energie.md, Camera.md et Mecanique.md. La lettre C de Camera.md identifie un risque logiciel, sans rapport avec le préfixe d’un condensateur.
- **KiCad** contient les rapports, la netlist et les empreintes des fichiers source de P1E. L’ERC en échec est volontairement conservé. Ne jamais fabriquer à partir de ces exports.
- **Entrees** contient les allocations d’origine, les affectations extraites, le résultat de compilation et les mesures R4 importées. Les calculs nouveaux sont dans **Mesures** et les deux CSV de **Bancs**. Les codes JLCPCB R3 restent des candidats de la révision antérieure.

## Recalcul et limites

Depuis le dossier extrait, sous Python 3.11 ou plus récent, lancer les commandes suivantes. Elles ne requièrent pas LTspice pour réanalyser les journaux fournis.

```sh
(cd Bancs && python3 verifier.py)
python3 analyse.py
python3 controle.py
```

Sous LTspice 26.2.1, ouvrir les fichiers .cir depuis leur propre répertoire ou lancer LTspice.exe -b avec chaque nom de circuit. Relancer ensuite les commandes précédentes. Les modèles TI présents dans le dossier proviennent du projet local. Leurs notices et limites s’appliquent. Les fichiers .raw et .db ne sont pas nécessaires pour les mesures consignées. Les chemins personnels des journaux et de la netlist ont été retirés.

Les quatre campagnes Defaut, Temoin, Memoire et Cable comportent 18 cas chacune. Defaut conserve trois diagnostics de nœuds flottants du modèle initial. Ses 18 cas sont exclus des conclusions. Temoin ajoute trois chemins de fuite de 1 GΩ et modifie le pas maximal de 50 à 250 µs. Le résultat logique reste identique. Ce contrôle ne prouve pas une convergence sur toutes les échelles de temps. La fenêtre KILL, le seuil comportemental à mi-alimentation et la source idéale de 3,3 V ne modélisent pas toutes les limites électriques.

Dans Bancs/Replay, les neuf campagnes paramétriques totalisent 199 cas et Charge.cir ajoute un transitoire de conversion. Les nouvelles études Branchement, Coupure et Etirement sont des modèles d’exploration. Les autres circuits reprennent le complément P1F et l’étude thermique. Les avertissements numériques de Charge.log limitent la précision. Ni la commande de charge ni l’OTP de l’AXP ne sont simulés par un modèle fournisseur. Les essais USB et les conditions à 27 °C ne sont pas une qualification ESD, thermique ou de durée de vie.

Les résultats de compilation concernent la branche ESP32CAMSW inchangée. Le lancement de python3 scripts/quality.py compile a utilisé une installation Arduino CLI temporaire limitée aux outils ESP32-S3 du cœur 4.0.0. Les bibliothèques et le sketch sont ceux de la branche. Aucun transfert sur carte. Les fichiers binaires et certificats ne sont pas dans l’archive.

Les PDF sont fournis prêts à lire. Pour les rééditer, edition.py nécessite Python-Markdown 3.8.2 et Google Chrome. Les sources de texte et figures.py accompagnent les résultats. Les détails d’environnement et de dates peuvent changer les empreintes numériques lors d’une réédition.
