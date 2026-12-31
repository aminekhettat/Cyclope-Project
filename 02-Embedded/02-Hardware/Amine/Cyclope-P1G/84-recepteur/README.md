# 84 · Filtrer EN au plus près du convertisseur

**À conserver pour essais comparatifs.** Le filtre limite les pointes lors du branchement USB quand le verrou est déjà alimenté. Une commande de blocage trop tardive ou un fil EN rompu permettent encore une mise en marche involontaire. Aucun essai porté ni fabrication de série.

## Configuration et choix de composant

Associer la [principale 84](KiCad/Marge/Principal.kicad_pro) au [verrou 83](../83-blocage/KiCad/Protege.kicad_pro), aux [touches 21](../21-humidite/KiCad/Limite/Touches.kicad_pro) et aux [deux sondes 67](../67-plages/README.md). Utiliser la [maquette 83](../83-blocage/Cyclope-Blocage.blend) comme enveloppe de travail. C41 garde son empreinte 0402 et sa position. Contrôler sa hauteur réelle avec les tolérances de montage.

Sur la feuille 03 du [PDF](Principal.pdf), C41 passe de 10 nF à 2,2 µF. La [référence Samsung](https://product.samsungsem.com/mlcc/CL05A225MQ5NSN.do) est une X5R de 6,3 V à ±20 %. Le [relevé JLCPCB](catalogue.csv) indique CL05A225MQ5NSNC, C12530. Cette pièce figure déjà sur les cartes. La [liste consolidée](ensemble.csv) conserve 203 positions achetées et 62 codes. Le contrôle compare les 509 connexions de broches et les 160 références de la principale au lot 77. Il vérifie que le fichier PCB est identique après substitution de la seule valeur de C41.

## Comprendre l’arbitrage

Lorsque la grille de Q1 est commandée, le courant du pont parasite trouve un retour de faible résistance vers la masse du verrou. À haute fréquence, cette masse bouge par rapport à celle du convertisseur. C41 ralentit les variations directement entre EN et la masse locale. Si le fil s’ouvre, seule la résistance locale R41 de 5,1 kΩ assure la décharge prévue. La constante de temps nominale R41 × C41 passe de 51 µs à 11,22 ms. Un condensateur ne supprime pas une fuite continue.

|Question|Résultat LTspice|Interprétation|
|---|---|---|
|[Branchement USB, 144 cas](prise.csv)|Verrou alimenté, ordre d’arrêt et fuite de 1 kΩ, pic maximal de 0,133 V contre 0,609 V au lot 83. En fonctionnement sans cette fuite, minimum de 1,925 V.|Marge dans ces conditions aux seuils du [TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf). Avec la fuite et RUN haut, le minimum de 1,127 V ne garantit plus la marche.|
|[Ordres et défauts, 112 cas](geste.csv)|À sec sur montage sain, EN franchit 1,2 V en 1,59 ms maximum et redescend sous 0,4 V en 0,10 ms environ. Avec 1 kΩ et 90 µs de retard, pic de 0,633 V. La décharge atteint 138,5 mA dans R27 en cas 0 à 1 kΩ.|Vérifier à l’oscilloscope les deux seuils et la tenue impulsionnelle de R27, Q1 et des pistes. Un niveau entre 0,4 et 1,2 V reste indéterminé.|
|[Perte du fil, 80 cas](rupture.csv)|En marche avec USB et fuite de 100 kΩ, EN reste au-dessus de 0,4 V pendant 31,812 ms au pire contre 0,144 ms avec 10 nF. À 10 kΩ, EN reste au-dessus de 1,2 V durant les 100 ms observées. Même à l’arrêt il remonte à environ 1,786 V.|Le blocage est à l’autre bout du fil. Une rupture peut donc isoler le convertisseur de sa protection. IN1 et IN38 restent ouverts.|
|[Retard de protection, 72 cas](retard.csv)|Avec 1 kΩ, toutes les capacités essayées restent sous 0,4 V à 20 µs. Une sur quatre dépasse 0,4 V à 50 µs. Toutes dépassent 1,2 V à 2 ms.|Aucune borne réelle du délai de mise en service de NRUN n’a été prouvée. Le filtre seul ne garantit pas la sécurité au retour d’une batterie vide.|

## Limites et reproduction

Le [bilan](bilan.txt) utilise la même numérotation des défauts que le [lot 83](../83-blocage/README.md). Les fenêtres de mesure diffèrent selon les bancs. Les durées ton et toff intègrent le temps sous 1,2 V pendant l’ordre de marche et au-dessus de 0,4 V pendant l’arrêt. Une durée nulle peut aussi indiquer un état initial incorrect. Contrôler systématiquement la tension avant l’ordre. Le balayage de retard explore 25 à 138 % de la capacité nominale pour tenir compte de la polarisation et de la dispersion. Ce sont des hypothèses à remplacer par des mesures. Le banc de rupture simplifie le faisceau en régime lent, sans inductance ni rebond. Les modèles ne prédisent ni la tension V33 ni l’exécution du logiciel.

Rejouer les quatre .cir avec LTspice 26 puis lancer `bash verifier.sh` avec KiCad 9 et Python. [ERC](Principal-erc.rpt), [DRC et parité](Principal-drc.rpt) sont rejoués sur la principale et le verrou.

Sur banc limité en courant, commander un arrêt, brancher le chargeur, puis répéter après décharge profonde simulée. Mesurer simultanément SYS, EN, V33, NRUN et les deux masses. Balayer les instants de coupure du fil avant, pendant et après l’appui. Contrôler les délais admissibles avec le responsable système et rechercher une coupure locale indépendante de la ligne EN. Répéter après humidité et vibration avant toute clôture.
