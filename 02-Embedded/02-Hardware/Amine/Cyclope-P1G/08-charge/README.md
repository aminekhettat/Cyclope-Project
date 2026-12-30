# 08 · F1, F5 et F7 · Partage de puissance sans configuration de l’ESP32

**Révision 08b** · J3 utilise 1 BAT, 2 TS et 3 GND. Écarter les anciennes fiches. [Vérification intercartes](../25-interfaces/README.md).

**Banc avec émulateur uniquement. La CTN seule ne suffit pas pour l’hypothèse 0 à 45 °C.** [Schéma](Charge.pdf) · [Nomenclature](nomenclature.csv) · [Rapport ERC](erc.rpt).

## Pourquoi séparer le chargeur et la jauge

Le [rapport du monobloc](../07-usb/erc.rpt) signale huit broches FB/LX et les broches GPIO1 et SW sans connexion. Sans configuration usine et règles d’inutilisation confirmées, aucun marqueur de déconnexion ne justifie leur état. L’AXP2101 reste en comparaison. Le [BQ25606](https://www.ti.com/lit/ds/symlink/bq25606.pdf) est une autre piste à découpage. Son réglage ILIM commence à 500 mA et sa détection sollicite D+ et D−. Sa substitution directe ne reprendrait pas le démarrage limité à USB100 et nécessiterait de réétudier le port de service.

Le [BQ24074](https://www.ti.com/lit/ds/symlink/bq24074.pdf) gère matériellement le chemin de puissance et la charge 4,2 V. Le [MAX17048](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX17048-MAX17049.pdf) mesure le pack par VDD. CTG, QSTRT et le pad exposé sont à la masse. Le processeur lit la jauge en I²C. Les rappels sont alimentés par V33 commuté. Mesurer les fuites réelles lorsque V33 est éteint. La téléphonie doit signaler toute donnée absente ou ancienne. PG_N bas indique une entrée valide, CHG_N bas une charge active. Une sortie CHG_N haute seule ne prouve pas une charge terminée. Détecter le clignotement de défaut et qualifier la compensation de température du modèle de cellule.

Le banc reprend les références JLCPCB [C54313](https://jlcpcb.com/partdetail/TexasInstruments-BQ24074RGTR/C54313) et [C2682616](https://jlcpcb.com/partdetail/MAX17048G%2BT10/C2682616). Les empreintes génériques VQFN et TDFN sont provisoires. Par exemple la bibliothèque donne 0,825 × 0,25 mm pour les plots du VQFN contre 0,6 × 0,24 sur l’exemple RGT0016C de TI. Confirmer le dessin associé au lot, le pad exposé et la pâte avant routage. Aucune disponibilité en quantité n’est garantie.

## Ce que mesurent les bancs

J1 reçoit une source protégée et limitée. Laisser CE_N ouvert pour que R1 inhibe la charge. SYS peut rester actif, d’où le besoin du verrou F7 en aval. EN2 est à zéro, EN1 à zéro par défaut. Activer USB500 uniquement après autorisation de la source. R3 reste connecté même hors mode ILIM. J3 reçoit un émulateur quatre quadrants et une résistance étalon entre TS et la masse. J2 reçoit le lecteur 3,3 V. Le schéma décrit le réglage de 3,2 kΩ. Les deux autres valeurs servent au dimensionnement.

La [fiche TI, tableaux électriques et §9.3.5.6](https://www.ti.com/lit/ds/symlink/bq24074.pdf) donne I = K / R. Avec K de 797 à 975 AΩ et R à ±1 %, les [72 simulations](limites.csv) bornent le plateau à courant constant. Ci-dessous, source à 5,25 V autorisée en USB500, pack à 3,2 V et charge système de 1 mA.

|ISET|Courant calculé|Pertes maximales du modèle|1,6 Ah / courant minimal|
|---|---:|---:|---:|
|5,1 kΩ|155–193 mA|0,397 W|10,34 h|
|3,2 kΩ|247–308 mA|0,632 W|6,49 h|
|2,7 kΩ|292–365 mA|0,749 W|5,47 h|

Avec RTMR de 67 kΩ, la durée de base minimale vaut 10 × 67 × 0,99 × 36 / 3600 = 6,633 h. Le réglage médian ne laisse que neuf minutes environ à capacité maximale avec cette division simplifiée. La phase à tension constante, la précharge et les ralentissements de minuterie en régulation empêchent de prédire une recharge complète. Le mode USB100 limite davantage le courant. À 858 mA de demande SYS, la batterie doit compléter l’apport. Le modèle fixe les tensions et ignore la dynamique DPPM. Aucun réglage validé à ce stade.

Dans les [81 balayages TS](sonde.csv), INTC varie de 72 à 78 µA. Le modèle NTC de 10 kΩ à ±1 % explore trois coefficients B. Les 54 défauts ouverts ou courts restent interdits. Sur 27 cas de sonde saine, 24 autorisent une partie de la charge en dehors de 0 à 45 °C. Le seuil haut atteint 56,1 °C. Cette plage est une hypothèse à remplacer par les limites de la cellule retenue. Le calcul utilise une loi exponentielle simplifiée et des seuils statiques. Il ne couvre ni l’hystérésis ni le décollement de la sonde.

## Reproduction et suite

Lancer python3 schema.py avec KiCad 9. L’export vérifie 71 broches connectées. ITERM reste intentionnellement libre pour le seuil par défaut et ALRT libre pour une lecture périodique. Exécuter LTspice -b sur limites.cir et sonde.cir puis python3 etude.py. Les valeurs 100 et −100 désignent une fenêtre vide. Confirmer polarité, signal CE_N au démarrage, blocage autonome sur pack invalide, température, minuterie, terminaison, reprise, courant OFF et absence de réveil sur appareil.
