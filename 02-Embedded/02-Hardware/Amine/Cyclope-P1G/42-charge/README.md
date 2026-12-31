# 42 · Charge, minuterie et retours d’état

**Variante retenue pour le banc.** Le [projet KiCad](KiCad/Charge/Principal.kicad_pro) passe de 30 à 25 connexions ouvertes. U101 reste un BQ24074. Ses réglages et ses retours sont reliés. La chaîne de puissance et l’autorisation GATE restent incomplètes. Ne pas connecter de cellule ni de source USB.

## Pourquoi remplacer cinq résistances par deux

|Fonction|[Lot 41](../41-arret/README.md)|Lot 42|Effet nominal calculé|
|---|---|---|---|
|Courant rapide|R104 et R105 en série, 3,2 kΩ|R104 seule, 3,3 kΩ ±1 %, [C25890](https://jlcpcb.com/partdetail/C25890)|278,1 à 269,7 mA|
|Minuterie|R106, R107 et R108 en série, 67 kΩ|R106 seule, 68 kΩ ±1 %, [C36871](https://jlcpcb.com/partdetail/C36871)|8,93 à 9,07 h|

Les deux références sont marquées disponibles dans le [relevé JLCPCB](catalogue.csv). R105, R107 et R108 sont supprimées. Les résistances initiales étant réutilisées ailleurs, le nombre de références distinctes passe de 55 à 57. Les trois cartes totalisent 176 composants dans le [tableau d’achat](ensemble.csv), hors éléments sans code. Consulter séparément la [nomenclature principale](nomenclature.csv).

La [fiche TI du BQ24074, sections 8.3, 8.5 et 10](https://www.ti.com/lit/ds/symlink/bq24074.pdf) donne I = K_ISET / R_ISET et t = 10 × K_TMR × R_TMR pour une durée en secondes et R_TMR en kΩ. Les facteurs de courant sont spécifiés en mode programmable sous conditions. Ici EN2 est à la masse. Le courant de charge réel reste limité par le mode USB, la charge de SYS, la tension et la température. USB100 limite l’entrée à 90–100 mA et USB500 à 450–500 mA. R103 de 5,1 kΩ sur ILIM ne plafonne pas le mode USB500 à 300 mA. L’activation de ce mode demande une autorisation de la source.

## Vérification physique

[ERC](Charge-erc.rpt), [DRC et parité](Charge-drc.rpt) sous KiCad 9.0.8 donnent zéro violation géométrique ou de schéma et zéro écart de parité. Les cinq réseaux refermés sont ISET, BQ_ILIM, CHG_N, PG_N et USB500. Le contrôle vérifie U401.12 pour la charge, GPIO41 pour la présence d’alimentation valide et U401.10 pour la sélection USB. CHG_N et PG_N sont actifs à zéro. Le pourcentage de batterie reste fourni par le MAX17048.

R104 occupe l’emplacement libéré de R107. R119 et D4 changent légèrement de position, avec un décalage de 0,05 mm pour D4. Les retours de masse, RET, CE_N, UART_TX et les pistes de réglage sont repris. L’[inventaire des vias](vias.csv) en compte 273 dont 56 dans les plages. Le faible jeu autour de la traversée ILIM entre C102, D4 et R17 exige une revue DFM. Les hauteurs de l’[assemblage Blender](Cyclope-Charge.blend) restent estimées. Sur 157 empreintes, le seul [contact de surfaces](contacts.csv) relevé est U4 contre le volume du pad thermique.

## Deux expériences LTspice

Le [premier banc](reglage42.cir) injecte un courant de mesure fictif de 1 µA et applique les formules de la fiche aux résistances équivalentes. Les [162 cas](reglage42.csv) croisent deux montages, trois tolérances, trois valeurs de chaque facteur et trois résistances de fuite. Le script recalcule chaque ligne indépendamment. Cette analyse ne reproduit pas un cycle de charge du silicium.

|Réseau|Réglage de courant|Durée de sécurité théorique|
|---|---:|---:|
|Lot 41 sec|246,6 à 307,8 mA|6,63 à 11,28 h|
|Lot 42 sec|239,1 à 298,4 mA|6,73 à 11,45 h|
|Lot 42, fuite de 100 kΩ en parallèle|247,1 à 308,2 mA|4,02 à 6,79 h|

Le [second banc](statut42.cir) ajoute 0,2 pF/mm aux longueurs de cuivre avec 1 mm par via. Les [144 cas](statut42.csv) couvrent trois alimentations, deux tolérances, trois charges, deux résistances de sortie et quatre fuites. Le test exige USB500 à 0,4 V maximum au repos et 1,4 V minimum en commande, et les retours libérés au-dessus de 75 % de V33 comme critère de tri.

|Fuite simulée|Retours corrects à 1 µs|À 10 µs|USB500 maximal à 10 µs|
|---|---:|---:|---:|
|1 TΩ|12/36|36/36|0,002 V|
|1 MΩ|12/36|36/36|0,038 V|
|100 kΩ|12/36|36/36|0,331 V|
|10 kΩ|0/36|0/36|1,809 V|

Dans le dernier cas, une fuite vers V33 peut donc sélectionner USB500 au repos. Les fuites sont des injections de défaut et les capacités des hypothèses. Le banc ignore les courants de polarisation internes, la logique de démarrage et le protocole USB. Vérifier le retour bas pendant le reset, la minuterie réelle et la température en boîtier fermé sur émulateur avant tout essai de charge. Conserver IN3 et IN6 ouverts.

## Reproduire sur une copie

Utiliser `bash rejouer.sh "$(mktemp -d)"` avec g++, KiCad 9, pcbnew, NumPy et Shapely. Les modifications du schéma et des pistes initiales sont dans charge.py. Les chemins complémentaires sont comparés à Charge.txt. Exécuter avec python3 les scripts controle.py, mesurer.py et modele.py, puis les fichiers .cir en mode batch sous LTspice 26.2.1 et enfin essais.py. Pour la géométrie, lancer `python3 enveloppes.py` puis `blender -b ../24-detrompage/Cyclope-Verrou.blend --python-exit-code 1 --python assemblage.py`.
