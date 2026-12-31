# F3, F4 et F7 · Arrêt autonome sur perte du signal de vie

**Conserver pour essais sur charges fictives.** Ce circuit demande au verrou de couper le produit si le processeur ne fournit plus de transitions. L’arrêt est mémorisé par le verrou. Le montage est une carte de laboratoire séparée de 18 × 12 mm. Il ne fait pas encore partie du routage principal ni de la coque. Aucun essai physique n’est acquis.

[Schéma PDF](Veille.pdf) · [Projet KiCad](KiCad/Veille.kicad_pro) · [Nomenclature propre au banc](nomenclature.csv) · [Catalogue](catalogue.csv) · [Résultats](bilan.txt)

## 1. Pourquoi agir sur le verrou ?

Au [lot 72](../72-reset/README.md), un GPIO39 bloqué haut maintient l’extension active. Pour éviter de dépendre d’une dernière écriture I²C, le banc agit sur MR_N, comme les protections thermiques du [verrou 67](../67-plages/README.md). Le chargeur peut rester alimenté par USB. Cette architecture exige que l’utilisateur puisse relancer le produit par une nouvelle action après correction du défaut.

|Banc|Raccordement prévu|Rôle|
|---|---|---|
|J1|V33 commuté|Alimenter la surveillance pendant la marche|
|J2|Masse commune|Référence électrique|
|J3|Générateur 3,3 V sur banc|Signal WDI, bas au repos par R1|
|J4|MR_N, broche 3 de J4 principal|Demander l’arrêt en parallèle de Q401 et des comparateurs|

Le [STWD100NYWY3F](https://www.st.com/resource/en/datasheet/stwd100.pdf) est la version N à drain ouvert, délai Y. EN actif à zéro est relié à la masse. Le délai entre transitions admissibles varie de 1,12 à 2,24 s pour une valeur typique de 1,6 s. L’impulsion basse dure de 140 à 280 ms si l’alimentation reste présente. R2 rappelle WDO vers V33. Le [SN74LVC1G07DBVR](https://www.ti.com/lit/ds/symlink/sn74lvc1g07.pdf) recopie un niveau bas sur MR_N. Il tient compte des alimentations séparées avec sortie à drain ouvert et courant Ioff spécifié à VCC nul. Le comportement pendant la rampe sous la tension de fonctionnement reste à mesurer.

La fiche ST évoque un rappel externe jusqu’à 6 V au §3.2 et indique VCC + 0,3 V au tableau 2. Le tampon évite d’exposer WDO au SYS permanent lorsque V33 est nul. Le [TPS3808](https://www.ti.com/lit/ds/symlink/tps3808.pdf) reçoit MR_N avec rappel interne typique de 90 kΩ en parallèle avec R25 de 10 kΩ.

Les cinq références sont indiquées en stock au relevé, dont [C46043](https://jlcpcb.com/partdetail/C46043) et [C7829](https://jlcpcb.com/partdetail/C7829). Les six pièces totalisent environ 0,24 à 0,48 USD hors assemblage. Les quatre pastilles de test ne sont pas des articles achetés. À 3,3 V, R1 de 2,2 kΩ absorbe 1,5 mA pendant l’état haut. Préférer des impulsions courtes, par exemple 1 ms toutes les 250 ms, soit 6 µA moyens dans R1 hors circuits intégrés.

## 2. Rejouer une perte de service

[Modèle temporel](veille73.cir) · [Journal](veille73.log) · [Mesures](mesures.csv)

Le banc réutilise le modèle du verrou 65 avec AON régulé et ajoute R25. Chaque scénario est joué sur trois hypothèses de temporisation du bouton et trois délais du chien de garde. L’appui, lorsqu’il existe, est relâché à 2,8 s. Le test vérifie EN avant l’appui, à 3,25 s et sur toute la fenêtre finale de 6,8 à 8 s, qui comprend une insertion puis un retrait USB.

|Cas|Stimulation|Résultat sur neuf essais|
|---|---|---|
|0|USB seul|9 restent éteints|
|1|Signal régulier dès 3,35 s|9 restent en marche|
|2|Aucun premier signal|9 coupent après 1,12 à 2,24 s de marche simulée|
|3|Gel après 4,2 s|9 coupent et restent éteints|
|4|Premier signal tardif à 4,35 s|3 coupent, 6 restent en marche|
|5|Impulsions parasites ou tâche autonome malgré le gel|9 restent en marche, défaut masqué|
|6 et 7|Rupture du retour MR_N ou transmission WDO inopérante|Aucune coupure sur 18 essais|
|8|Fuite de 10 kΩ vers SYS sur MR_N pendant le gel|9 coupent|
|9|Pont de 100 Ω vers SYS sur MR_N|Aucune coupure. État électrique hors qualification|

Le compteur idéal démarre avec EN > 1 V. Il reprend à zéro pendant une impulsion valide. Le modèle représente la première expiration par une fenêtre de 140 ms, écourtée si le convertisseur tombe. Il ne simule ni les tentatives périodiques suivantes ni le démarrage analogique réel. La voie de défaut 7 neutralise le tampon. Les chronogrammes ne démontrent pas le fonctionnement lors d’une coupure de masse, d’une baisse lente de V33 ou de la défaillance du verrou. Le test USB suppose SYS déjà établi par une batterie émulée.

## 3. Vérifier les niveaux séparément

[Modèle électrique](niveaux73.cir) · [Journal](niveaux73.log) · [96 mesures](niveaux.csv)

Le second banc impose des états statiques de WDI et WDO pour caractériser les marges. La commande de sortie est forcée pour ce test, indépendamment du chronomètre. Résistances à ±1 %, V33 entre 3 et 3,6 V, SYS entre 3,2 et 4,4 V. Les résistances de sortie, capacités parasites et courants de fuite sont des hypothèses. Le critère combine les seuils de WDI, du tampon et de MR_N avec un courant statique WDO inférieur à 1,2 mA.

Les 48 essais à 1 MΩ et 47 kΩ passent. À 10 kΩ, 16 sur 24 passent avec une marge minimale de seulement 15 mV sur les cas favorables. Les huit fuites de MR_N vers la masse peuvent empêcher la libération. À 1 kΩ aucun cas ne satisfait l’ensemble des critères. Ne pas injecter de court-circuit sur une carte alimentée sans limitation adaptée.

## 4. Contrat à respecter avant intégration

1. Sur générateur, vérifier le premier front avant le délai minimal à partir de la montée de V33. Sur ESP32-S3, mesurer le démarrage à froid, après défaut et en maintenance. GPIO40 est une piste à étudier, actuellement non raccordée et partagée avec MTDO. Ne pas y brancher le banc sans vérifier le multiplexage.
2. Produire les fronts après contrôle de progression de la tâche principale, de la caméra en mode capture et du dialogue avec U401. En attente de téléphone, contrôler la progression du mode attente. Un PWM libre, une interruption périodique seule ou un simple trafic réseau peuvent masquer un blocage.
3. Enregistrer simultanément WDI, WDO, MR_N, SAFE, EN, V33 et SYS. Bloquer les tâches séparément, vérifier l’arrêt manuel pendant le défaut et répéter avec les deux orientations du connecteur USB. Mesurer tout retour de courant quand V33 est absent.
4. Si le démarrage dépasse 1,12 s, revoir le délai ou le mode de démarrage avant intégration. Vérifier aussi que le délai maximal est acceptable pour les fonctions concernées. Le chien de garde ne remplace ni les protections de courant ni la coupure thermique.

## Reproduction

Lancer bash verifier.sh pour générer la carte double face et le schéma avec KiCad 9. [ERC](erc.rpt), [DRC et parité](drc.rpt) sans anomalie, 21 broches connectées vérifiées. Lancer python3 modele.py, puis les deux .cir en mode batch sous LTspice et enfin python3 bilan.py. Le script catalogue.py prend le chemin des pages JLCPCB locales nommées par code. IN6 et IN30 restent ouverts.
