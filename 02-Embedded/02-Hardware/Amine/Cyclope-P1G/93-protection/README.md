# 93 · Protection USB intégrée et surveillance de la cellule

**Décision de revue — réserver le BQ24315 à la comparaison sur banc.** Il supprime les ponts sensibles à l'humidité des lots 90 à 92 et gagne 2 V de tenue absolue en entrée. Il peut aussi conduire vers le connecteur sans protection contre les surintensités dans ce sens. Le retenir pour la série exige de résoudre ce défaut et de mesurer la chute de tension. Garder la [paire 90](../90-fronts/README.md) comme témoin. Aucune mise en fabrication, connexion de cellule ou utilisation portée.

[Schéma principal](Principal.pdf) · [Carte huit couches](KiCad/Marge/Principal.kicad_pro) · [Verrou inchangé](KiCad/Protege.kicad_pro) · [Assemblage](Cyclope-Protection.blend) · [Résultats](bilan.txt) · [Protocole](mesures.csv)

## 1. Comprendre les fonctions

Le courant entre par J1 et traverse le réseau USB5 protégé par U5, avant de rejoindre U2. Le BQ24315 prend en charge les défauts de la source, la limitation du courant, le démarrage progressif et un contrôle complémentaire de surtension de cellule. Le BQ24074 reste le chargeur avec partage de puissance. Le MAX17048 reste la jauge. La sortie VBUS de U2 ne constitue pas un ordre de marche. Le verrou 90 garde ses six fils, dont INH sur la broche 6.

Le [TPS25961](https://www.ti.com/product/TPS25961) est limité à 21 V absolus en continu, trop près du défaut étudié à 20 V avec les pointes calculées sur USB5. Le [BQ24314](https://www.ti.com/lit/ds/symlink/bq24314.pdf) propose aussi une coupure fixe à 5,85 V typiques. Le [BQ24315](https://www.ti.com/lit/ds/symlink/bq24315.pdf) ajoute une régulation linéaire en amont de la coupure. Seul ce dernier est intégré et simulé dans ce lot. La fiche SLUS817A, pages 2 à 5 et 12 à 15, est la référence pour les seuils et le fonctionnement inverse.

|Broche U2|Choix|Justification|
|---|---|---|
|1 IN|USB5, C36 2,2 µF 50 V|Vérifier au moins 1 µF effectif en tenant compte de la tension, de la tolérance et du vieillissement.|
|2 VSS et 9 EP|Masse, deux chemins de retour|Broche 2 reliée directement au via de masse voisin. Via sous la plage thermique vers le plan. Vérifier la dissipation et la faisabilité du remplissage.|
|3 NC, 4 FAULT_N|Sans connexion|La 3 est réservée. La 4 est une sortie à drain ouvert. Le logiciel peut constater une perte de charge, sans distinguer sa cause via U2.|
|5 CE_N|Masse|Protection autonome au branchement. Le retrait de la source réarme le compteur après défaut persistant.|
|6 VBAT|BAT_MON via R126 de 100 kΩ vers BAT|Détection supplémentaire à 4,30–4,40 V. À 10 nA, erreur voisine de 1 mV. Conserver un pack protégé indépendamment.|
|7 ILIM|R3 de 24,9 kΩ à 0,1 %|La fiche donne 0,9 à 1,1 A. Le réglage USB100 ou USB500 du chargeur reste indispensable.|
|8 OUT|VBUS, C37 4,7 µF 10 V près de U2, C101 10 µF près de U101|Évaluer le découplage local et le courant d'appel ensemble. Vérifier 1 µF effectif local au minimum.|

Le seuil interne de sous-tension monte à 2,6–2,8 V. La plage recommandée en entrée commence à 3,3 V. Un franchissement de seuil ne suffit donc pas à établir un fonctionnement valide. La protection de polarité négative du [TPS259474](https://www.ti.com/lit/ds/symlink/tps25947.pdf) disparaît aussi. L'entrée du BQ24315 doit rester au-dessus de −0,3 V. Tester les retraits rapides et les rebonds sur émulateur.

## 2. Implantation et achats

|Fonction|Lot 90|Carte 93|
|---|---|---|
|U2|TPS259474LRPWR|BQ24315DSGR, C330400|
|R3|2,55 kΩ|RT0402BRD0724K9L, C852664, ancienne référence de R4|
|R4, R16, R17, R18|Seuils externes|Supprimées|
|R126|Absente|0402WGF1003TCE, C25741|
|C36|1 µF|CL31B225KBHNNNE, C50254|
|C37|3,3 nF sur DVDT|CL10A475KP8NNNC, C1705 sur VBUS|

Les [cinq références](catalogue.csv) étaient indiquées disponibles lors du relevé. Le [BQ24315DSGR](https://jlcpcb.com/partdetail/C330400) était annoncé entre 1,0256 et 1,5433 USD hors assemblage. [Ensemble](ensemble.csv) de 205 positions pour 64 références distinctes contre 208 et 66. Les prix de la série et la disponibilité des autres postes restent à confirmer.

Le [dessin local](KiCad/Marge/Cyclope.pretty/DSG0008A.kicad_mod) suit le plan TI DSG0008A 4218900/E. Les huit plages de 0,50 × 0,25 mm sont au pas de 0,50 mm. La plage centrale de 0,90 × 1,60 mm reçoit deux ouvertures de 0,90 × 0,70 mm, soit 87,5 % de pâte en aire nominale. À valider avec le pochoir et le procédé [POFV JLCPCB](https://jlcpcb.com/news/free-via-in-pad-6-20-layer-pcbs-pofv). Le via thermique unique diffère du réseau de vias conseillé par TI. Il faut mesurer la température de jonction estimée sous charge et défaut.

Le [contrôle](controle.txt) retrouve 161 références, 511 broches et 323 vias sur la principale. Les pistes changent autour de U2, y compris BQ_ILIM et CHG_N. La dérivation BAT rejoint le plan In4. Les deux cartes passent ERC, DRC et parité, sans liaison ouverte. Le [relevé de proximité](proximite.csv) indique 0,105 mm entre BAT_MON et le via UART_RX. La marge de 5 µm au-dessus de la règle KiCad de 0,10 mm demande une revue de fabrication. Blender ne relève pas d'intersection nominale des cinq nouveaux volumes avec les autres pièces. Les soudures, tolérances, vibrations et joints restent à qualifier.

## 3. Comparaison LTspice 26.2.1

Ces neuf bancs utilisent des modèles comportementaux distincts. Aucune macro constructeur ne reproduit ici la dynamique interne complète du BQ24315. Les comptes décrivent la grille testée, sans probabilité de panne.

|Banc|Cas|Interprétation|
|---|---:|---|
|[Câble](cable93.cir) · [données](cable.csv)|288|U2 ouvert. À 5,25 V, augmenter C36 fait monter la pointe USB5 de 7,160 à 7,635 V et le courant câble de 12,75 à 16,21 A dans le modèle sans limite active de source. À 20 V, maximum de 27,684 V et 1,05 mJ dans R40. Le fusible en aval ne limite pas ces pointes.|
|[Écrêtage](marge93.cir) · [données](marge.csv)|36|Sur le modèle 8/20 µs du [lot 52](../52-retours/README.md), 28,748 V au pire. Marge de 1,252 V face à 30 V absolus. La tenue aux décharges électrostatiques IEC reste à vérifier séparément.|
|[Hystérésis](reprise93.cir) · [données](reprise.csv)|45|Après 6,3 V, neuf retours sur neuf à 5,25 V. Le pire seuil descendant vaut 5,71 − 0,11 = 5,60 V. Le modèle ne simule pas le délai interne de reprise de 8 ms typiques.|
|[Chute](chute93.cir) · [données](chute.csv)|144|À 5 V et 500 mA, minimum de 4,541 V contre 4,659 V au lot 90. Trois cas sur douze sous 4,63 V contre zéro. À 4,75 V, douze contre dix. Les 170 et 280 mV à 1 A sont extrapolés linéairement. Le [BQ24074](https://www.ti.com/lit/ds/symlink/bq24074.pdf) peut réduire le courant entre 4,35 et 4,63 V.|
|[Appel aval](appel93.cir) · [données](appel.csv)|360|Les rampes imposées de 10 µs plafonnent dans 72 cas sur 72. Durée maximale de 127 µs. Aucune saturation à 500 µs ou 1 ms. La rampe réelle et l'autorisation de consommer le courant USB restent à mesurer.|
|[Saut en marche](saut93.cir) · [données](saut.csv)|144|Comparateur à 6 V, délai de 200 ns et plafond à 1,1 A, pointe de 5,594 V. Avec les hypothèses dégradées de 1 µs et 5 A, 6,427 V. Ce dernier courant dépasse les limites du circuit. Régulation linéaire omise, VCOMP observé sur seulement 50 µs.|
|[Court-circuit](court93.cir) · [données](court.csv)|48|À 176 µs de limitation et 64 ms entre tentatives, maximum de 14,78 mJ sur quinze essais et 5,59 W instantanés dans le passage. Le compteur est imposé. Vérifier le verrouillage réel et la température.|
|[Batterie](sonde93.cir) · [données](sonde.csv)|64|Avec fuite de 1 MΩ, huit cas sur seize restent sous le seuil à 4,45 V. La rampe sert à lire la tension de sonde. Elle ne modélise pas la temporisation de coupure.|
|[Retour](retour93.cir) · [données](retour.csv)|96|Une alimentation parasite de 4,2 V à travers 0,3 Ω sur OUT peut produire 3,99 V et 399 mA côté prise sur 10 Ω. Le témoin à isolation idéale donne zéro à l'arrondi. Il s'agit d'un défaut imposé sur VBUS. Le BQ24074 sain comporte sa propre protection inverse.|

## 4. Prochaine décision

Comparer une entrée à blocage inverse garanti avec la variante 93 à l'aide du [plan de mesure](mesures.csv). Exiger une protection de la cellule indépendante de R126, vérifier le retour de charge et l'arrêt du produit, puis répéter les contrôles [ESD](../02-esd/README.md) après humidité et vibrations. IN4, IN16, IN17, IN18 et IN19 restent ouverts sur la définition de référence. Ajouter IN48 à IN50 pour la variante.

Pour reproduire, partir d’une copie du dossier avec les lots précédents. Lancer python3 variante.py, exécuter les neuf fichiers .cir dans LTspice et conserver les journaux homonymes. Lancer bash verifier.sh avec KiCad 9.0.8, Python pcbnew et Shapely, Blender 5. Les contrôles comparent la liste des broches, les coordonnées des plages et les références aux exports KiCad. La synthèse se trouve dans [bilan.txt](bilan.txt).
