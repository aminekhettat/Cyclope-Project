# H03 · Courant USB avant démarrage

**Décision en attente.** La conception doit séparer la détection de la source, l’autorisation de charge et le démarrage du produit. Le branchement USB ne doit jamais armer le verrou. Les options ci-dessous concernent la monocarte et conservent les protections d’entrée. Aucune restriction aux seuls chargeurs USB-C n’est actée.

## Point de départ vérifié dans KiCad

Le [contrôle](controle.py) lit le PCB témoin P1E. Il confirme 220 nF côté prise, 10 µF côté AXP, C37 de 3,3 nF et R3 de 2,55 kΩ. La [fiche TI TPS25947](https://www.ti.com/lit/ds/symlink/tps25947.pdf), tableau des variantes et §7.3.5, distingue deux fonctions. Le TPS259474L de P1E ouvre le circuit après dépassement. Son seuil nominal vaut 3334 / 2550 ≈ 1,31 A. Le TPS259470L peut limiter activement après temporisation. Les broches auxiliaires changent. La substitution exigerait une nouvelle revue. Aucun de ces réglages ne constitue une permission de tirer ce courant.

Sur un port de données USB 2.0 classique, distinguer avant configuration, après configuration et suspension. Les comparaisons à 100 mA, 500 mA et 2,5 mA s’appuient sur le [tableau de synthèse Microchip AN 19.7](https://ww1.microchip.com/downloads/en/AppNotes/AN19.7-Application-Note-DS00002950A.pdf). Vérifier le courant réellement accordé, le descripteur ROM et les règles de suspension. Une annonce Type-C renforcée suit ses propres règles. Le [STUSB4500L](https://www.st.com/resource/en/datasheet/stusb4500l.pdf) fournit deux sorties à drain ouvert pour 1,5 A et 3 A, valides après attachement. Qualifier aussi la chute d’annonce. Ne pas doubler les résistances Rd intégrées.

## Comparaison de quatre comportements

[216 essais](sourceH03.csv) et [72 essais après accord](accordH03.csv) sous LTspice. Les résistances câble et source sont de 0,15 ou 0,55 Ω. Les tensions sources sont de 4,75 et 5,25 V. La rampe idéale de sortie suit 0,606 V/ms, la charge de 5 ou 12 µF précède un appel de 30 mA inspiré du §6.5.3.1 de la [fiche AXP2101](https://datasheet.lcsc.com/datasheet/pdf/4f32bb3c83a61e426b4e09c536b24324.pdf). La demande de 100, 500 ou 1 500 mA se réduit près d’un seuil de 4,36 V ±3 %. Les trois coins associent les variations du seuil et de la limite de courant. Les auxiliaires sont supposés consommer 0,5 mA.

|Option|Courant total établi simulé|Résultat et décision|
|---|---:|---|
|0 · Chemin de charge inhibé|0,5 mA|Le processeur doit être alimenté par batterie pour programmer sur ce port. Pas de recharge.|
|1 · TPS2553 avec ILIM relié à IN|50,5 à 100,5 mA|24 cas sur 72 dépassent 100 mA et tous dépassent 2,5 mA. Écarter comme garantie avant configuration.|
|2 · TPS259470L à 3,32 kΩ, source renforcée|100,5 à 1 150,5 mA|44 cas sur 72 dépassent 500 mA. Limiteur seul jusqu’à 735 mW simulés. Risque thermique important.|
|3 · TPS2553 à 100 kΩ, après accord de 500 mA|100,5 à 306,3 mA|Aucun dépassement de 500 mA dans le modèle établi. Inhiber avant accord et en suspension. Jusqu’à 227 mW simulés dans le passage série.|

Le [TPS2553DBVR](https://www.ti.com/lit/ds/symlink/tps2553.pdf) utilise les équations 1 à 3 avec une résistance de 100 kΩ ±1 % déjà référencée C25741. Le code C55266 correspond à la limitation active. Le modèle à verrouillage TPS2553DBVR-1 a un autre comportement. Le [bilan](bilan.txt) vérifie la composante capacitive au milieu de la rampe. Les options actives maintiennent au moins 4,728 V sous la sonde de 30 mA. Cela ne démontre ni l’acceptation réelle du chargeur ni une terminaison avec un courant disponible réduit.

Ces essais ne simulent ni la dynamique interne des commutateurs et du PMIC, ni les courts-circuits, ni la connexion immédiate de C36, ni les états CC, ni les transitions de suspension. Le limiteur actif de l’option 3 doit être placé en aval de la protection de surtension. L’amont et les condensateurs requis doivent rester dans le budget d’appel de courant. La rampe commune représente une consigne idéale à vérifier sur la chaîne réelle.

## Approvisionnement et arbitrage

Le [relevé JLCPCB](catalogue.csv) donne 0,86 à 1,52 USD pour le TPS259474L et 0,29 à 0,53 USD pour le TPS2553DBVR, contre 12,07 à 14,91 USD pour le TPS259470L. Le STUSB4500LBJR est proposé à 2,12 à 3,49 USD. Comparer le FUSB303TMX et le TUSB320LIRWBR, en vérifiant leurs sorties autonomes, leur alimentation et leur comportement à 20 V. Le TUSB320LAIRWBR est affiché indisponible. Les prix excluent passifs, logique, protection, montage et contrôle.

Deux cas restent à départager. Une charge autonome réservée aux sources annonçant au moins 1,5 A simplifie l’autorisation mais limite la compatibilité. La recharge également sur PC demande une preuve d’autorisation USB, y compris si le produit est arrêté et le processeur hors tension. L’absence de firmware interdit de supposer l’énumération réussie. Maintenir ouverts les [risques](AMDEC.csv). Ni changement de schéma ni début de routage. Les [contrôles KiCad](../01-faisabilite/README.md) ne qualifient que le témoin.

Pour reproduire, exécuter `python3 autorisation.py`, lancer sourceH03.cir et accordH03.cir en mode batch LTspice, puis `python3 controle.py >bilan.txt` avec pcbnew. Pour le catalogue, utiliser `python3 catalogue.py` suivi du chemin d’un répertoire de cache vide.
