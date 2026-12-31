# H23 · Couper le convertisseur sur perte de PG

**Conclusion de conception.** Le retour PG vers KILL permet au TPS3424 de mémoriser une coupure après sa fenêtre initiale. Il laisse passer des défauts précoces et ne couvre pas toute la zone de sous-tension de l’ESP32-S3. Conserver cette variante comme témoin d’essai. Ne pas l’adopter seule.

[Résultats LTspice](bilan.txt) · [Calculs continus](marges.csv) · [AMDEC](AMDEC.csv) · [Schéma candidat](pilote100/Verrou.pdf) · [Référence H12](../12-verrou/README.md) · [Reset H22](../22-reset/README.md)

## Modification évaluée

Garder les deux mémoires de U82 et la commande de U83. Déconnecter U84.8 de MEM. Relier U84.8 à PG du TPS63802 et rappeler ce nœud par R11 à PILOTE, broche 3 de U83 avant R89. Le passage de PG à zéro tire KILL bas. Après la fenêtre initiale, DEM tombe et U83 cesse d’alimenter EN. Même lorsque la cause disparaît, le convertisseur éteint maintient PG bas sous réserve que SYS reste valide. La prochaine pression délibérée ouvre une nouvelle fenêtre.

**Exclusion de raccordement.** Isoler ce nœud de GPIO40 et du MR du superviseur H22. Il peut atteindre SYS. Aucun lien direct avec V33 ou avec un rappel interne vers V33. H23 ne résout donc pas le besoin d’anticiper CHIP_PU. Une combinaison avec H22 exigerait une interface ou une autre stratégie de surveillance. Conserver les protections et l’arrêt volontaire STOP_N.

|Variante|Constat|
|---|---|
|H12 avec KILL piloté par MEM|Le défaut PG seul ne retire pas EN|
|[R11 10 kΩ vers MEM](memoire/Verrou.pdf)|Après défaut MEM reste haute et la sortie PG basse. Jusqu’à 457,15 µA simulés dans cette branche, soit environ 11 mAh par jour|
|[10 kΩ vers PILOTE](pilote/Verrou.pdf)|Après le même défaut, la sortie est basse. Au démarrage, charge continue majorée à 533 µA à 4,8 V|
|[100 kΩ vers PILOTE](pilote100/Verrou.pdf)|Charge majorée à 96,56 µA à 4,8 V. R11 C25741 déjà comptée dans H19. Pas de pose supplémentaire par rapport à H12 + H07, à condition de déplacer cette résistance|

## Dimensionnement et limites de preuve

Le [TPS3424A11C13A](https://www.ti.com/lit/ds/symlink/tps3424.pdf), §7.3.1.3, ignore KILL pendant tSINT + tKILL après l’appui court qualifié. Avec 50 et 500 ms et les précisions de ±10 %, le banc explore 495 à 605 ms. La discrimination de 250 ns et la propagation de 300 ns sont typiques. Le filtre de 790 ns du banc donne environ 548 ns au milieu de l’excursion. Il ne reproduit pas le filtrage interne.

Le [TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf), tableau 9-1, autorise un rappel PG sous 5,5 V et spécifie 0,4 V à 1 mA. Pour SYS de 3,16 à 4,8 V, KILL bas dispose d’au moins 548 mV de marge sous cette hypothèse. PG chute typiquement à 90 % de la cible, soit 2,97 V pour 3,3 V. Un creux à 2,99 V peut violer la plage ESP sans détection. La perte simultanée de SYS et de V33 sort du domaine démontré.

La [sortie 2Y de U83](https://assets.nexperia.com/documents/data-sheet/74LVC2G126_Q100.pdf) est spécifiée à VCC − 0,1 V pour 100 µA. Le calcul inclut R11 et le pont 56/47 kΩ à −1 %, plus 1 µA de charge. À 3,16 V, en appliquant les tolérances défavorables, les marges continues calculées sont de 156 mV sur EN haut et 825 mV sur KILL haut avec fuite de 225 nA. Le calcul ne couvre pas la charge capacitive. À 5 V le point de 100 µA est dépassé. La commande DEM vers 2A reste à qualifier, en particulier de 3,6 à 4,5 V où le tableau VIH est discontinu et à partir de 4,5 V où les bornes de 0,7 SYS ne donnent aucune marge. Vérifier également l’entrée CLK de U82. Les bancs modélisent ces transferts logiques de manière idéale.

## 348 cas sous LTspice 26.2.1

Le modèle comportemental reprend le banc H12. Aucun macromodèle fabricant du système complet. La tension SYS est imposée. L’état PG est synthétisé après environ 3 ms de EN et les défauts sont appliqués directement à PG. Le transistor est représenté par 400 Ω, approximation qui peut sous-estimer VOL. Le banc utilise un seuil EN unique de 1,07 V. Les six coins combinent trois profils temporels et deux profils de fuite, sans balayage exhaustif indépendant.

|Scène du [banc 100 kΩ](pilote100H23.csv)|Observation sur six essais|
|---|---|
|0 et 10, marche normale et excursion de SYS en marche|EN reste actif|
|1, PG ne se libère pas au premier essai|Six arrêts après la fenêtre, avec alimentation transitoire initiale|
|2, défaut de 10 ms à 0,95 s|Six défauts ignorés|
|3, défaut à 1,35 s|Quatre arrêts, deux défauts ignorés|
|4 et 5, défaut à 1,65 s, touche libre puis maintenue|Douze arrêts, aucune reprise avant un nouvel appui|
|6, sous-tension invisible sur PG|Six défauts ignorés par construction|
|7 et 8, arrêt volontaire puis défaut prolongé|Six arrêts dans chaque cas|
|9, touche coincée dès l’origine|Aucun départ avant relâchement et nouvel appui|
|11, impulsion PG basse de 15 µs après masquage|Six arrêts. Le délai de détection du convertisseur en amont reste à ajouter|

[USB simulé indirectement](usb100H23.csv). Scènes 0 à 4, repos, touche coincée depuis la mise sous tension, arrêt forcé par appui long, arrêt logiciel et défaut touche maintenue. SYS passe à 4,8 V en 1 ms à 3,52 s puis revient après 200 ms. Sur 30 essais, 20 excursions réelles et 10 témoins à tension constante. Aucune activation de EN entre 3,5 et 4,19 s. Les 30 appuis volontaires à 4,2 s sont acceptés. Ces essais excluent les PHY USB, les PMIC, les interruptions de SYS et les retours caméra. Le produit reste à tester sur source réelle, batterie vide ou débranchée, et carte vierge.

## Reproduction et intégration

1. Depuis H23, lancer python3 generer.py, puis LTspice -b sur les cinq .cir. Rapatrier les .log en normalisant les chemins et fins de ligne. Lancer python3 controle.py > bilan.txt et python3 marges.py. Les colonnes de temps sont en secondes et les courants en ampères dans les CSV LTspice. La variante 0 du témoin représente une liaison de 50 Ω sans PG.
2. Lancer python3 kicad.py avec KiCad 9.0.8 et pcbnew. Les trois projections reprennent les bibliothèques de H12. Pour chacune, 69 broches vérifiées y compris J0 virtuel, ERC sans anomalie, parité sans écart, zéro violation géométrique à 0,15 mm, 44 liaisons non routées. Six écarts à 0,20 mm sur U83. [ERC](pilote100/erc.rpt), [DRC](pilote100/drc.rpt), [essai à 0,20 mm](pilote100/drc-020.rpt). Rectangle témoin de 141,03 mm², 18 poses avec R11 déplacée, 14 passifs 0402 ou 0603, quatre couches. Aucun routage ni contrôle 3D produit.
3. Étudier une détection matérielle indépendante pour les défauts précoces et les creux hors seuil PG. Le firmware garde caméra et radio inhibées tant que la séquence n’est pas validée. Il ne peut garantir le verrouillage sur carte vierge. Ne pas clôturer la protection USB, le verrou ni la protection caméra avant essais couplés.
