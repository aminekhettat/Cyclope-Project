# H43 · Profil usine AXP2101 et charge sans firmware

**Décision.** Garder l’AXP2101 comme cible. Ne pas supprimer le verrou sur la seule foi de PWROK ni raccorder une cellule réelle à la variante tant que le profil du lot et la protection thermique ne sont pas démontrés. Le code C3036461 et les fichiers disponibles ne fournissent aucun relevé traçable sur carte vierge. Le seuil chaud constitue un écart distinct du risque de réveil par USB.

[Qualification et preuves à recueillir](qualification.md) · [Grille de lecture vierge](releve.csv) · [Décodeur local](profil.py) · [Résultats LTspice](bilan.txt) · [AMDEC](AMDEC.csv) · [Rapport ERC](erc.rpt)

## 1. Marche et arrêt autonomes

La [fiche X-Powers V1.4](https://datasheet.lcsc.com/datasheet/pdf/4f32bb3c83a61e426b4e09c536b24324.pdf), §§6.5.2 et 6.5.4, décrit un BATFET normalement coupé à la connexion de la batterie seule. Le registre 12h bit 3 dépend des eFuse. Un verrou alimenté par SYS peut donc être incapable de détecter le tout premier appui. Une valeur haute de ce bit ne suffit pas à démontrer la tension disponible pendant le premier contact. Observer les deux situations sur batterie seule, puis après retrait du câble.

La broche 29 PWROK est maintenue basse au démarrage puis tirée vers le haut après stabilisation des sorties internes. REG25[1:0] donne 8 à 64 ms, REG25[4] active un contrôle après 128 ms et REG10[3] peut autoriser un redémarrage par mise à zéro externe. Les seuils de 0,8 et 1,3 V publiés sont des seuils d’entrée. Ils ne donnent pas la capacité à piloter EN. PWROK n’identifie pas la personne ayant demandé la marche. Si une insertion USB suffit à activer le PMIC, PWROK peut suivre. Le bouton PWRON seul ne sera acceptable qu’après les vérifications de [H39](../39-arret/README.md) et de la [fiche de qualification](qualification.md).

## 2. Contradiction de la protection thermique

Le §6.7.4 de la fiche indique environ 45 °C pour l’arrêt de charge à chaud. La table de REG55 donne 58h × 2 mV = **176 mV** et mentionne environ 55 °C. Le tableau 6-3 donne 246 mV à 45 °C et 177 mV à 55 °C pour la TH11-3H103F à 50 µA. L’écart documentaire est donc d’environ dix degrés. À froid, REG54 donne 29h × 32 mV = 1 312 mV. Le registre 50h peut même dissocier TS de la charge. L’arrêt du boost indiqué au §6.7.4 ne démontre pas la coupure du TPS63802 externe.

Les [précautions générales de LiPol](https://www.lipolbattery.com/LiPo-Battery-Safety-Precautions.html) indiquent 10 à 45 °C. Cette hypothèse de comparaison doit être remplacée par les limites signées du pack retenu. La MF55 de H35 était proposée pour la variante B. Son évaluation ci-dessous ne vaut pas sélection pour AXP.

## 3. Simulation des entrées TS

Trois bancs de 72 exécutions chacun. Les deux premiers réutilisent les courbes extrêmes de résistance de la [MF55 103F3950](https://datasheet.lcsc.com/datasheet/pdf/f36bccf85d58bfcb9e5d5cf4fcd1b688.pdf) extraites dans [H35](../35-pack/mf55.py). Balayage de −5 à 55 °C. Courant supposé permanent de 47,5 à 52,5 µA, dérive supplémentaire de résistance de ±3 %, résistance de retour de 35 mΩ sous 0, 0,32, 0,8 ou 1 A. Ces dispersions sont exploratoires. Le retour décale TS de 0 à 35 mV. Son décalage tombe quand la charge cesse. Les simulations statiques ne résolvent ni les oscillations de reprise ni l’inertie thermique. Les seuils calculés supposent le mode de surveillance actif et ignorent les autres inhibitions du chargeur.

|Banc|Résultat|
|---|---|
|[Valeurs usine de la table](thermique.csv)|Seuil froid entre 2,17 et 6,80 °C. À 10 et 45 °C, le critère TS seul resterait permissif dans 72 cas sur 72. Même à 50 °C, 64 cas sur 72 restent au-dessus de 176 mV. À 55 °C, 23 cas.|
|[Fenêtre resserrée hypothétique](seuils.csv)|832 et 294 mV, hystérésis supposées de 32 et 4 mV. Arrêt à froid de 11,71 à 16,73 °C, reprise de 12,56 à 17,62 °C. Arrêt à chaud de 35,24 à 43,06 °C, reprise de 34,91 à 42,68 °C. À 35 °C ambiants, la marge peut tomber à 0,24 °C avant même l’échauffement de la cellule.|
|[Défauts statiques](defauts.csv)|Court-circuit de 0,1 Ω sous 36 mV. Ouverture vers 1,805 V avec un plafond hypothétique de 1,8 V. Une résistance fixe de 10 kΩ reste entre 475 et 560 mV et peut masquer la perte de couplage thermique. Plusieurs répétitions sont identiques car la CTN est remplacée. Le solveur a convergé par Gmin après échec de Newton direct dans les 72 cas.|

Une seule modification de la polarisation ne règle pas les deux limites. À 10 et 45 °C, il faudrait simultanément I × R10 ≥ 1 312 mV et I × R45 ≤ 176 mV pour rencontrer les deux bornes, en négligeant le retour commun. Cela exige R10/R45 ≥ 7,45. Même en prenant la plus haute tension à 10 °C et la plus basse à 45 °C dans la grille, le rapport ne dépasse pas 5,73. Pour la MF55 testée, changer le courant seul ne suffit donc pas. Les seuils du second banc ne sont pas les valeurs POR du composant. Une écriture logicielle après allumage ne protège pas la première charge sur carte vierge.

## 4. Contrôle du profil et de la carte

Le décodeur ne pilote aucun bus. Remplir une copie de releve.csv avec deux caractères hexadécimaux par champ puis lancer python3 profil.py copie.csv. Le code 1 signale un fichier rejeté, 2 une alerte et 3 un relevé qui exige encore des mesures. Les alertes cumulent des hypothèses alternatives du projet, dont l’appui natif de 2 s, le verrou sur SYS et la LED de type A. Ne pas les confondre avec des défauts de fabrication du PMIC. Les limites de tension, les plages de charge, les choix JEITA, les tolérances, le courant autorisé par le port et les eFuse non lisibles ne sont pas qualifiés automatiquement. [Exemple fictif](exemple_fictif.json) réservé au test du décodeur.

Rejouer les trois .cir avec LTspice 26.2.1, puis python3 controle.py, python3 -B tests.py et python3 controle_kicad.py. Les 7 168 valeurs de champ testées isolément vérifient l’exécution du décodeur et le maintien de la décision non libératoire. Les 23 mutations ciblées et les 6 fichiers malformés valident des rejets spécifiques. Ces tests n’établissent pas les réglages réels du lot.

Le contrôle KiCad rejoue la maquette H35 sur copie temporaire de P1E, quatre couches, sans pistes. J3.1 est BAT, J3.2 et U1.31 sont TS, J3.3 est GND. Les [14 erreurs de placement initiales](initial.rpt) tombent à zéro après les déplacements H35. Le [DRC final](final.rpt) présente 235 connexions ouvertes et aucune erreur de parité. L’ERC conserve les dix erreurs de broches non connectées sur U1, broches 4, 5, 8, 9, 21, 22, 25, 26, 32 et 35. Elles correspondent aux sorties et retours des cinq convertisseurs. Ne pas les masquer par des croix de non-connexion sans preuve de désactivation et consigne de câblage. Aucun routage ni modification du projet de référence.
