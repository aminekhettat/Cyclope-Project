# F3 et F4 · Essai isolé de commande de XCLK

**Ne pas charger ce programme sur Cyclope.** Il sert à préparer un essai à 20 MHz sur un ESP32-S3 isolé avec charge fictive. Aucune carte n’a été programmée. Le code ne pilote ni alimentation, ni capteur, ni traducteur. Le risque IN7 reste ouvert.

## Vérification des deux cartes du lot 35

Le [tableau des interfaces](interfaces.csv) recoupe les [16 affectations du logiciel de travail](../12-interface/affectation.csv), les netlists exportées par KiCad et les plages PCB de court et double. Le sens A vers B de XCLK est commandé par DIR2 de U302 au niveau haut. Le signal quitte U4.19 (GPIO11), arrive à U302.6 (A5), ressort sur U302.16 (B5) et rejoint J2.13. La disponibilité réelle dépend aussi des alimentations et de OE_N.

Le brochage est cohérent sur les deux variantes. Seules XCLK, PCLK et Y4 ne présentent aucune connexion manquante sur les deux réseaux traversés. Un 1 dans les deux dernières colonnes signale que le DRC trouve au moins une coupure sur le réseau concerné. Les autres colonnes décrivent la destination prévue. Les rapports ERC, DRC et parité sont régénérés par `python3 controle.py` avec KiCad 9.0.8. Les 85 et 84 connexions manquantes interdisent un essai sur produit.

## Étude de sensibilité

[160 cas LTspice](xclk36.csv) couvrent les deux tracés, cinq résistances de source hypothétiques, deux fronts, deux charges, deux impédances et deux tensions (3,3 V ± 5 %). La période nominale est 50 ns. Le calcul porte sur un front montant et un front descendant. Le tableau donne les extrêmes indépendants du [modèle](xclk36.cir) sur double.

|Source équivalente|Maximum|Minimum|Retard maximal à mi-tension|
|---:|---:|---:|---:|
|18 Ω|4,017 V|−558 mV|301 ps|
|30 Ω|3,595 V|−140 mV|431 ps|
|42 Ω|3,451 V|−0,22 mV|578 ps|
|55 Ω|3,446 V|≈ 0 mV|720 ps|
|68 Ω|3,442 V|≈ 0 mV|850 ps|

L’augmentation de la résistance de source réduit les excursions et ralentit le front. La [fiche TI SCES875C §5.3](https://www.ti.com/lit/ds/symlink/sn74axc8t245.pdf) indique 0 à 3,6 V pour l’entrée, VIL maximal 0,8 V et VIH minimal 2 V dans cette plage de VCCA, avec limite de 10 ns/V. Le calcul moyen entre 0,8 et 2 V reste sous 0,86 ns/V dans la [synthèse](synthese.csv). Un premier passage ne permet pas de détecter tous les franchissements multiples ni de garantir la pente instantanée. Le modèle sans écrêtage n’établit pas le courant de protection. Voir aussi les limites absolues et la note 2 du §5.1.

**Aucune résistance en ohms ne peut être attribuée aux codes logiciels avec ces simulations.** Les cinq valeurs balayées incluent toute la résistance de sortie équivalente. Aucun composant ajouté à la nomenclature. Privilégier un réglage vérifié au banc si toutes les marges sont respectées, sinon instruire un amortissement série.

## Protocole pour l’équipe

1. Rejouer `python3 banc.py`, simuler xclk36.cir en batch sous LTspice 26.2.1 et lancer `python3 mesures.py`. L’extraction des longueurs utilise les branches mesurées du lot 35. Relancer les calculs après chaque modification du cuivre.
2. Exécuter `bash tester.sh` pour tester le protocole sur PC puis `bash compiler.sh` avec Arduino CLI et esp32:esp32 4.0.0. Consulter le [résultat des tests sur PC](protocole.txt) et la [compilation](compilation.txt). Les fonctions matérielles simulées dans test.cpp restent en dehors du dossier [BancXCLK](BancXCLK/BancXCLK.ino).
3. Pour un futur essai isolé, utiliser un module de développement compatible dont GPIO11 est libre, un retour de masse court et une charge de test caractérisée, sans autre pilote. La fréquence reprend le logiciel ESP32CAMSW à la révision 756007d9e6e87e9ba475547e8f61445663f08558. Utiliser une sonde dont la capacité est incluse dans le bilan. Observer en premier à la source, puis au bout du trajet d’essai.
4. Le banc démarre avec la broche en entrée. À 115200 bauds, envoyer X0 suivi d’une fin de ligne, puis X1, X2 et X3 séparément après chaque retour au repos. Chaque fenêtre demandée dure cinq secondes. S permet l’arrêt anticipé. Le code relit les paramètres [GPIO](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/gpio.html) et [LEDC](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/ledc.html). Seul l’oscilloscope mesure la fréquence, le rapport cyclique et les niveaux physiques.
5. Conserver les acquisitions, tension d’alimentation, charge totale, référence de sonde, niveau relu, extrêmes et pente pour chaque essai. Après validation électrique sur la carte complète, vérifier le comportement du pilote caméra réel après initialisation et réveil, puis la mire et les données sous radio selon IN7. Aucune de ces preuves physiques n’est encore acquise.
