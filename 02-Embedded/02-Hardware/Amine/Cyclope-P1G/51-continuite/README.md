# 51 · Première carte principale entièrement raccordée

[KiCad P1G-51](KiCad/Continuite/Principal.kicad_pro) · [Schéma PDF](Schema.pdf) · [Assemblage Blender](Cyclope-Continuite.blend) · [Carte interactive des sondes](Points.html) · [Nomenclature des trois cartes](ensemble.csv)

**Décision de revue** — Retenir cette révision comme base de vérification. La carte principale passe les contrôles de connectivité KiCad. La fabrication, la connexion d’une cellule ou du module caméra et les essais portés restent suspendus. Aucune clôture AMDEC sur le seul résultat de CAO.

## 1. Comprendre les deux dernières connexions

|Réseau|Implantation retenue|Conséquence pour les essais|
|---|---|---|
|INT_N|R403 de 10 kΩ déplacée près de U401.13 et reliée au V33 de U401.16. Observation sur TP43.|Le [TCA9538 de TI](https://www.ti.com/lit/ds/symlink/tca9538.pdf) utilise une sortie à drain ouvert. Le rappel établit l’état haut. Aucun GPIO de U4 ne reçoit directement cette interruption. Lire périodiquement les entrées par I²C et détecter les lectures périmées.|
|BAT|TP12 passe en face avant près de U102, sur une dérivation de 0,8 mm du réseau de jauge.|Comparer les tensions à J3 et à U101 pendant les pointes de courant. TP12 seul ne donne pas la tension réellement disponible au chargeur.|

Le déplacement de TP10 dégage R403. La dérivation USB5 s’allonge au total de 0,35 mm. VBUS et UART_RX changent de tracé à longueur constante. Les [chemins USB](chemins.csv) demeurent identiques. Les [seize signaux caméra](interfaces.csv) et les GPIO de l’ESP32-S3 sont inchangés. Aucun achat supplémentaire. La nomenclature regroupe 174 pièces codées et 58 références. Le stock, les empreintes exactes et les substitutions demandent une nouvelle revue avant approvisionnement.

## 2. Vérifier la carte et les accès

- [ERC](Continuite-erc.rpt) et [DRC avec parité](Continuite-drc.rpt) sous KiCad 9.0.8. Zéro violation, zéro ouverture et zéro différence de parité. Le minimum général d’isolement a été porté à 0,10 mm, valeur déjà imposée par la classe de nets. Aucune exclusion DRC. Les contrôles portent sur le schéma saisi, y compris les broches volontairement inutilisées.
- [Géométrie](geometrie.csv) sur huit couches, épaisseur nominale 1 mm. Les [capacités JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities/) indiquent 0,09 mm entre pistes multicouches à 1 oz, 0,10 mm entre piste et plage, 0,15 mm entre plages CMS de réseaux distincts et 0,20 mm du perçage d’un via à une piste. La largeur minimale dessinée est de 0,10 mm. Le calcul polygonal trouve 0,20 mm au minimum entre [plages de réseaux distincts](plages.csv). Ces limites dépendent du procédé.
- Sur [299 vias](vias.csv), 201 ont un perçage de 0,15 mm et une pastille de 0,30 mm, 98 sont en 0,20/0,40 mm. 72 se trouvent dans des plages. Exiger confirmation du remplissage et de la métallisation plane, des tolérances, de l’empilage, des coûts et des ouvertures de masque. La marge de 75 µm est nominale. Vérifier aussi les faibles espacements au sein d’un même réseau, les retours RF et les impédances sur les sorties de fabrication.
- [Blender](contacts.csv) retrouve uniquement le contact prévu de U4 avec la réserve thermique. Les boîtiers et la cellule sont encore représentés par des volumes de travail. [Points.html](Points.html) montre les deux faces avec les coordonnées KiCad. La vue arrière est en miroir. Les [24 positions](sondes.csv) donnent au minimum 0,52 mm du centre à l’obstacle modélisé, soit 0,12 mm de marge latérale pour une tige hypothétique de diamètre 0,8 mm centrée, hors tolérances. Ce rayon ne dimensionne pas la pointe de contact. Vérifier séparément celle-ci sur chaque plage et contrôler le gabarit en 3D.

## 3. Lire les 276 simulations LTspice

|Banc|Résultat|Limite et décision|
|---|---|---|
|[INT_N, 96 cas](interruption51.csv)|Avec 100 kΩ de fuite vers la masse, les 24 cas dépassent 70 % du rail 2 µs après relâchement. À 22 kΩ, aucun des 24 ne passe même après 9 µs.|Le critère de lecture est une hypothèse du banc. Garder TP43 comme diagnostic. Une fuite peut imiter une interruption. Confirmer l’événement par lecture de U401.|
|[TP12, 72 cas](sonde51.csv)|Avec 10 MΩ, écart maximal simulé de 13,93 mV entre pack et sonde et de 62,92 mV entre sonde et chargeur. À 1 kΩ de fuite, jusqu’à 4,20 mA.|Le modèle simplifie les tronçons et reprend une résistance de plan de 25,4 mΩ du lot 50. Une fuite de 1 kΩ représente un défaut, pas un appareil de mesure normal.|
|[UART_RX, 36 cas](serie51.csv)|Avec une source de 20 Ω, excursions de −0,239 à 3,539 V. À 50 Ω, de −0,051 à 3,342 V.|Le modèle réparti suppose 6 ps/mm et 40 ou 60 Ω. Mesurer l’adaptateur de programmation et son câble avant de fixer l’amortissement de la liaison.|
|[Charge, 72 cas](chute51.csv)|À 4,75 V et 500 mA, 10 des 12 cas passent sous le repère de 4,63 V retenu au lot 45. Minimum 4,409 V.|La sonde est ramenée à l’entrée USB5. Courant imposé et U2 déjà passant. La réduction de charge, les transitoires de branchement et la dissipation de R40 restent à qualifier.|

**IN15 reste ouvert.** Contrôler le repérage des faces et le gabarit hors tension sur une maquette, puis avec émulateur limité en courant après revue de sécurité. Comparer les mesures simultanées aux deux extrémités, consigner le décalage et son incertitude. Ne pas utiliser TP12 seul pour valider la marge du chargeur. Les résultats se trouvent dans [bilan.txt](bilan.txt).

## 4. Reproduire et décider de la suite

Depuis le dossier 51, lancer les commandes ci-dessous. Le premier script reconstruit le cuivre dans un dossier temporaire. Les autres contrôlent le projet publié. Calculer les quatre .cir avec LTspice en mode batch avant essais.py.

```bash
bash verifier.sh "$(mktemp -d)"
python3 controle.py
python3 mesurer.py
python3 chemins.py
python3 fabrication.py
python3 carte.py
python3 enveloppes.py
blender -b ../24-detrompage/Cyclope-Verrou.blend --python-exit-code 1 --python assemblage.py
kicad-cli sch export pdf -o Schema.pdf KiCad/Continuite/Principal.kicad_sch
python3 essais.py
```

Revoir ensuite l’empilage et les règles réelles du fabricant, le courant de retour, la protection de la cellule, les seuils thermiques, le verrou sur perte d’alimentation et le module caméra exact. Prévoir les essais ESD suivant le [plan IEC](../02-esd/README.md), puis les essais environnementaux sur produit fermé. Chaque validation requiert une révision identifiée et des mesures traçables.
