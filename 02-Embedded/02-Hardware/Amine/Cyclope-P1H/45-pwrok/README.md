# H45 · PWROK suffit-il pour autoriser le 3,3 V ?

**Décision de conception.** Garder l’AXP2101 et ne pas supprimer l’autorisation indépendante à ce stade. Un même niveau de PWROK, appliqué assez longtemps, donne le même résultat après un appui voulu ou une mise en marche automatique du PMIC. Un diviseur ou une temporisation ne distingue pas ces causes. La solution native pourrait être réexaminée si un profil usine garanti exclut ces réveils sur toute la série et si le comportement bouton bloqué est démontré.

## Raison physique

La [fiche AXP2101 V1.4](https://datasheet.lcsc.com/datasheet/pdf/4f32bb3c83a61e426b4e09c536b24324.pdf), sections 6.5.4.2 et suivantes, décrit des démarrages configurables par VBUS, batterie, IRQ ou franchissement de 3,3 V en charge. La broche 29 indique que les sorties sont prêtes. Elle peut aussi participer au redémarrage si elle est tirée vers le bas. Vérifier REG10 et REG25 avant de la charger. Une écriture du firmware arrive trop tard au premier branchement. Conserver les gestes et l’arrêt forcé de [H39](../39-arret/README.md) et les contrôles de [H43](../43-profil/qualification.md).

[Calcul de 105 combinaisons](marges.csv). Pour le diviseur R89 de 160 kΩ et R85 de 137 kΩ, la tension EN vaut (Vsource / Rh + I) / (1 / Rh + 1 / Rb), avec Rh égal à R89 plus la résistance interne de PWROK. Les résistances externes sont à 1 %. Les fuites de 0 à ±1 µA sont des hypothèses. Les seuils montants du [TPS63802, section 8.5](https://www.ti.com/lit/ds/symlink/tps63802.pdf) vont de 1,07 à 1,13 V, les descendants de 0,97 à 1,03 V. À 1,8 V le démarrage est impossible avec ce diviseur. À 3,3 V, pour dépasser 1,13 V avec 1 µA absorbé, la résistance interne doit rester inférieure à 70,95 kΩ. À 3,06 V cette limite tombe à 45,23 kΩ. Ni la valeur de PWROK ni son impédance ne sont garanties par ces calculs.

## Banc de simulation

[Netlist](reveilH45.cir) et [résultats](reveil.csv). Origine des temps après stabilisation de SYS à 4,4 V. Deux fronts de VBUS à 5 V couplés par 1 pF, EN à 15 pF supposés. Une source de Thévenin impose PWROK. Seul le convertisseur utilise le [modèle TI adapté](../../Cyclope-P1F/Complement/TPS63802_TRANS.LIB), avec L1 de 470 nH, 16 µF effectifs et 1 kΩ à la place du processeur. Le temps simulé de 550 µs exclut la séquence interne du PMIC. La résistance de charge représente un démarrage peu chargé. Vérifier le courant réellement tiré par le module, la décharge des rails, les entrées USB et la caméra au banc. Les avertissements de coefficient de diode du modèle TI sont conservés dans le journal.

|PWROK injecté|Crête EN|Crête rail ESP|Interprétation|
|---|---:|---:|---|
|0 V, couplage USB seul|0,300 V|34 µV|Silencieux dans ce modèle|
|3,3 V via 100 Ω, 2 / 10 / 100 µs|1,259 à 1,522 V|34 µV|EN franchi, pas de montée significative simulée|
|3,3 V via 100 Ω, 500 µs|1,522 V|3,359 V|PG atteint 3,349 V|
|3,3 V via 100 kΩ, 500 µs|1,139 V|3,358 V|Démarrage à valeurs nominales, marge de seulement 9 mV face au maximum du seuil|
|1,8 V via 100 Ω, 500 µs|0,830 V|34 µV|Même une commande volontaire échouerait|

Le résultat à 100 µs ne garantit aucune durée de rejet sur silicium. À 500 µs, même 39 µs environ après le retrait de PWROK, le rail est encore à 3,33 V. Refuser toute activation non commandée. Ne pas conclure que l’AXP émet effectivement ces impulsions.

[Schéma isolé](Signal.pdf). Deux résistances 0402 déjà dans Ac, extrapolation interdite à la BOM complète du verrou. Sept broches vérifiées en incluant J0 virtuel. ERC sans message. Sur quatre couches, DRC géométrique à 0,15 et 0,20 mm et parité sans erreur. Une liaison ouverte attendue entre résistances, code 5. Aucun routage produit.

Rejouer LTspice en batch avec la bibliothèque indiquée dans le même répertoire temporaire, puis rapatrier le journal, lancer python3 controle.py, python3 marges.py, python3 schema.py puis python3 placement.py. Le [protocole d’acquisition](banc.md) complète ces simulations. Les 36 tests de python3 tests.py vérifient le lecteur de captures. Aucune mesure sur carte.
