# Carte principale GEN3 · Révision 26

**Proposition de banc.** Conserver l’ESP32-S3-WROOM-1-N16R8 et le verrou matériel séparé. Remplacer les fonctions de l’AXP2101 par un chargeur BQ24074, une jauge MAX17048 et les alimentations dédiées. L’extension I²C TCA9538PWR pilote les commandes lentes. Le bus caméra reste distinct. L’extension demande du logiciel sur l’ESP32 et aucun programme supplémentaire côté batterie.

[Projet KiCad](KiCad/Principal.kicad_pro) · [Schéma PDF](Principal.pdf) · [Nomenclature carte](nomenclature.csv) · [Trois cartes](achats.csv) · [Relevé JLCPCB](catalogue.csv) · [Rapport ERC](erc.rpt)

Aucun routage intégré à cette étape. Le PCB du lot 16 comporte encore l’AXP2101. Ne pas l’associer à ce schéma. Les connecteurs J4 et J5 sont des zones de soudure avec faisceaux spécifiques. Le pack, le capteur, les faisceaux et la mécanique restent à qualifier. Essais prévus sur charges fictives, sans cellule, sans capteur et hors port.

## Suivre l’énergie et les signaux

|Feuille|Ce qu’il faut suivre|Contrôle avant mise en service|
|---|---|---|
|01|USB5 arrive avant U2, VBUS après U2. Le réseau RC amortit la connexion.|Reprendre les défauts de R40 et les transitoires du [lot 17](../17-entree/README.md).|
|02|VBUS alimente U101. BAT, TS et GND arrivent dans cet ordre sur J3. SYS alimente le verrou.|Contrôler la CTN et la polarité. Les réglages USB100 et USB500 limitent le courant d’entrée, distinct du courant de charge.|
|03|J4 reçoit SYS et renvoie RUN_EN. R41 et C41 sont au récepteur. ARM est observable sur TP41.|Vérifier la perte de masse et le démarrage sans appui au branchement. Le verrou est sur la [carte séparée](../24-detrompage/README.md).|
|04|GPIO47 et 48 portent BAT_SDA et BAT_SCL. GPIO39 commande IO_RESET_N. GPIO41 lit PG_N du chargeur et GPIO42 FAULT_N de la caméra.|GPIO40, également MTDO, reste libre. Le PG convertisseur va sur TP42. Ne pas brancher de sonde JTAG sur ces lignes. Vérifier les états au démarrage et pendant chaque type de reset.|
|05|J5 va aux [touches](../21-humidite/README.md). PB rejoint J4. Q401 commande MR_N en drain ouvert.|Le programme peut demander l’arrêt. Tester sa durée réelle et le retour de MR_N à la coupure de V33. Vérifier le bouton long même si le programme est figé.|
|06|CMD0 alimente PRE, CMD1 et CMD2 autorisent VIO et AVDD. Les trois résistances USB_ILIM, BQ_ILIM et CAM_ILIM ont des réseaux séparés.|La variante essayée suppose VIO à 1,8 V, AVDD à 2,8 V et DVDD interne. Le plan du module doit confirmer cette hypothèse.|
|07|U301 traduit D0 à D7. U302 traite horloges, synchronisation et commandes. U303 traduit le SCCB.|Contrôler les alimentations absentes, les délais et les lignes flottantes avant activation.|
|08|J2 reprend le brochage présumé du module 3 Mpx. La broche 10 est isolée sur cette variante.|Interdire tout raccordement réel avant d’établir la fonction de cette broche, l’orientation et la séquence fournisseur.|

## Contrat logiciel proposé

A0 et A1 à la masse donnent 0x70 en adresse 7 bits. La jauge utilise 0x36. Le [TCA9538](https://www.ti.com/lit/ds/symlink/tca9538.pdf) démarre avec les ports en entrée et la mémoire des sorties à un. Une inversion des deux écritures peut donc alimenter la caméra, demander 500 mA et déclencher STOP.

|Bit|Signal|Repos après initialisation|
|---|---|---|
|0 à 2|CMD0, CMD1, CMD2|0, rails inhibés|
|3|OE_N|1, adaptateurs parallèles isolés|
|4|SCCB_EN|0, liaison isolée|
|5|USB500|0, conserver 100 mA sans autorisation de la source|
|6|STOP|0, transistor bloqué|
|7|CHG_N|Entrée active à zéro. Un niveau haut seul ne prouve pas une charge terminée.|

1. Maintenir GPIO39 bas puis établir RESET_ESP bas, PWDN haut et XCLK inactif. Démarrer le bus à 100 kHz. Libérer IO_RESET_N par GPIO39 haut et respecter les temps de la fiche TI.
2. Écrire 0x08 dans le registre 0x01, relire et comparer. Écrire ensuite 0x80 dans 0x03 et vérifier. À tout échec, forcer GPIO39 bas et annoncer « état batterie indisponible ». Ne pas maintenir une ancienne jauge à l’écran ou à l’oral.
3. Lire le bit 7 du registre 0x00 avec PG_N et la jauge. Maintenir les sorties via une image logicielle distincte. Ne pas recopier une lecture d’entrée vers les sorties. Réserver tout changement de rail à une séquence fournisseur validée.
4. Si FAULT_N descend, invalider l’image et inhiber l’extension par GPIO39. Tester la perte de SDA, de SCL, la réinitialisation logicielle et le blocage processeur séparément. Le programme de diagnostic du lot 12 ne met pas en œuvre ce contrat.

Références de conception · [ESP32-S3-WROOM-1](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) · [BQ24074, tableau EN2/EN1](https://www.ti.com/lit/ds/symlink/bq24074.pdf) · [TCA9406, entrée OE](https://www.ti.com/lit/ds/symlink/tca9406.pdf) · [TCA9538PWR chez JLCPCB](https://jlcpcb.com/partdetail/C2652286)

## Résultats et limites

- **KiCad 9.0.8** donne zéro erreur et zéro avertissement. [La comparaison](empreintes.csv) porte sur 157 empreintes et 483 broches connectées. Elle compare les identifiants électriques des pastilles, en ignorant les ouvertures sans numéro. Le second contrôle couvre 140 broches selon un contrat indépendant, dont les broches réservées. Les cinq mutations sont rejetées. Restent les dimensions réelles, les connexions internes, la polarité et les marges électriques.
- **[Bus et reset](bus.csv)**. Sur 90 cas, le temps de montée de 30 à 70 % atteint 282,4 ns à 150 pF, 470,7 ns à 250 pF et 753,1 ns à 400 pF. Avec 2,2 kΩ, démarrer à 100 kHz. Garder 400 kHz en attente de mesures. Le modèle représente une seule ligne et une résistance de sortie de 100 Ω. Une fuite de 10 kΩ vers V33 rend le reset bas indéterminé avec le rappel de 4,7 kΩ. Vérifier à l’oscilloscope les seuils de 0,2 et 0,8 fois V33 de RESET, notamment la marge de sortie haute du GPIO.
- **[Repli](repli.csv)**. Sur 54 cas, le modèle impose les états logiques et calcule les tensions analogiques. La cause 0 représente la libération des sorties après reset, la cause 1 un bus figé sans reset et la cause 2 une mauvaise initialisation. Avec 100 kΩ ou 1 MΩ de fuite, le cas 0 respecte le critère interne de 0,4 V maximum sur CAM_REQ et USB500 et de 80 % minimum sur OE_N en fin de fenêtre. La cause 1 maintient les commandes et la cause 2 active prématurément les sorties. Une fuite de 10 kΩ compromet le repli. Les filtres ne garantissent pas la sécurité en défaut permanent.
- **AMDEC IN6 ouverte**. Aucun modèle interne du TCA, du BQ ou du processeur dans ces deux calculs. L’essai de blocage logiciel avec stimulation réelle reste indispensable. Étudier une inhibition matérielle indépendante et vérifier le comportement de la jauge lorsque V33 est absent.

## Reproduire les essais

Depuis ce dossier, lancer les fichiers [bus26.cir](bus26.cir) et [repli26.cir](repli26.cir) dans LTspice 26.2.1 en mode batch. Conserver les journaux texte à côté des circuits. Sous Linux, exécuter `python3 generer.py` puis `python3 verifier.py` avec KiCad 9, ses bibliothèques et pcbnew. Le premier programme importe les netlists des bancs numérotés et recrée le projet. Le second relit le schéma par KiCad et contrôle les mesures. Modifier la source avant toute régénération.

Le relevé couvre 176 positions sur 55 références. P désigne la carte principale, 14V le verrou et 14T les touches avec les valeurs des révisions ultérieures. Pour renouveler le relevé, exécuter `python3 catalogue.py /tmp/catalogue-cyclope-neuf` avec un dossier neuf. La présence au catalogue ne garantit ni quantité, ni prix de série, ni assemblage des empreintes personnalisées.

## Décision de placement

Les 55 fiches publiques concordent sur le MPN et indiquent InStock au relevé. La somme pondérée des fourchettes publiques donne 16,54 à 28,10 USD pour les seules références listées. Ce calcul ne constitue pas un devis.

La [projection des empreintes](surface.csv) atteint 1 389 mm² sur 1 643 mm² cumulés, soit 84,5 %. Le script surface.py utilise pcbnew et Shapely. Les quatre pièces imposées U4, J1, J2 et J3 sont découpées sur le contour du lot 16. Les autres pièces utilisent leur zone de dégagement ou le rectangle englobant pour les deux rubans. L’estimation ne réserve ni accès de soudure, ni passage des pistes, ni volume en hauteur. Les deux traducteurs et l’extension représentent ensemble 168 mm². Comparer les boîtiers compacts et les contraintes de fan-out avant de figer les dimensions.
