# R2 – Simulations complémentaires et décisions

Le 30 décembre 2026, LTspice 26.2.1 sous Wine. Les six bancs sont indépendants. Les formes d’onde du chargeur, des sorties AXP, du processeur et du capteur sont des hypothèses. Les modèles TI adaptés de la campagne Sequence couvrent le convertisseur et le régulateur du cœur. Ils ne modélisent ni les effets de température ni le courant de repos. Aucun essai physique. P1E reste interdite de mise en service avec caméra.

## V1, V7 et V8 – Charge et verrouillage

Verrou.cir croise trois profils de réveil de U1 (aucun automatisme, câble, seuil batterie de 3,3 V) avec dix cas. Dans l’ordre, fonctionnement normal, bouton maintenu, retrait du pack, charge inhibée par sonde, pack absent, PWROK ouvert, PWROK bas, DCDC1 absent, défaut bref et appui initial. Le filtre de 100 ms et ses seuils sont expérimentaux. La mémoire est réalisée par deux états capacitifs à commande comportementale, avec effacement prioritaire. La détection physique de la durée d’arrêt forcé reste à concevoir.

La demande d’arrêt arrive à 0,8 s. Retrait USB à 1,1 s, retour avec rebond à 1,5 s puis seconde interruption de 2 à 2,4 s. De 0,91 à 6 s, aucun réveil sur 30, EN inférieur à 33 mV. Le rail logique idéal ignore la décharge réelle. Les 24 cas aptes démarrent sur appui initial et redémarrent sur nouvel appui à 6 s. Les six autres restent bloqués par PWROK bas ou DCDC1 absent. Le défaut bref efface la demande dans les trois profils. La mémoire, la détection et le chargeur ne sont pas implémentés sur carte par cet essai.

Charge accélérée sur 0,45 F depuis 3,1 V avec 300 mA, consigne 4,2 V, résistance équivalente 0,1 Ω et arrêt théorique à 125 mA. Les 24 cas avec pack et sonde admis atteignent environ 4,188 V et un courant nul de 4,6 à 4,9 s. Une charge externe de 150 mA fait repasser sous 4,1 V et relance la charge sans réveil. Six cas restent inhibés. Seuils hypothétiques. La sonde est un indicateur imposé. La capacité ne représente ni l’autonomie ni la chimie. Vérifier la détection réelle, le profil usine, la tolérance de terminaison et l’état initial sans micrologiciel.

## V2 et V7 – Défaut fugitif et énergie résiduelle

Inhibition.cir combine cinq situations, deux commandes et deux rappels de 9,5 ou 10,5 kΩ. Avec simple rappel, une source à 2,1 V suffit encore à commander EN. Après un défaut bref, la commande remonte. Ajouter un seuil expérimental de 2,9 V sur DCDC1 et une mémoire inhibe les six combinaisons dégradées (faible au départ, chute ou défaut signalé, deux rappels). EN après arrêt reste sous 165 mV avec 500 Ω de résistance de serrage. Les cas 0 et 4 sont volontairement identiques électriquement. Un fil ouvert qui ressemble à un état valide échappe aux deux méthodes. Tester une confirmation indépendante. Le seuil de 2,9 V concerne ici le signal DCDC1 uniquement.

Vidange.cir compare 12 décharges de 3,6 à 0,4 V, source ouverte. Pour 60 µF, une branche de 100 Ω donne 13,18 ms contre 13,18 s avec 100 kΩ. Vérification analytique par la constante RC multipliée par ln(9). Ce critère de comparaison du rail ne remplace pas le seuil logique de EN. Mesurer aussi la réinjection depuis les interfaces. L’essai exploratoire de décharge de 5 Ω a été interrompu et exclu.

## V3 – Séquence et défaut de la caméra

Camera.cir commande entrée-sortie, analogique puis cœur à 0,1, 0,4 et 0,7 ms. Ordre inverse à l’arrêt normal. Ordre et délais à confronter à la référence de nappe. L’entrée principale passe de 3,46 à 3,0 puis 3,3 V. Charges du cœur, analogique et entrées-sorties de 96, 44 et 10 mA. Le cœur utilise TLV75515P_TRANS. Les autres voies sont des sources et interrupteurs simplifiés. Le modèle d’une seule ligne de retour utilise un rappel 2,2 kΩ et une chute de 0,35 V.

Sur 36 simulations, seules les 12 à 27 °C sont retenues. Le cœur atteint au maximum 1,516 V et descend à 1,495 V dans la fenêtre chargée avant défaut. Retour logique mesuré en fin d’arrêt jusqu’à 129 mV sans isolation contre moins de 0,51 mV avec isolation modélisée. Sur injection vers 3,3 V en 1 µs, la surveillance à constante de temps de 1 µs mémorise le défaut mais laisse passer jusqu’à 3,096 V en analogique et 3,101 V en logique. La variante logique 1,8 ou 2,8 V reste à confirmer. Vérifier toutes les broches, les limites absolues et le séquencement en panne avant connexion.

Les 24 sorties à 0 et 50 °C sont conservées pour audit uniquement. Le modèle cam15.lib exclut explicitement les effets thermiques. Les valeurs extrêmes numériques ne sont donc pas des prédictions. La fiche Texas Instruments TLV755P SBVS320D, tableau des caractéristiques électriques, donne une précision de ±1,5 % pour une sortie d’au moins 1 V sur la plage générale aux conditions indiquées. À 1,5 V cela représente 1,4775 à 1,5225 V, avant prise en compte des différences de charge et des transitoires. Source https://www.ti.com/lit/ds/symlink/tlv755p.pdf

## V2 – Limites sur batterie

Batterie.csv croise six tensions à vide de 2,9 à 4,2 V, quatre résistances totales de 0,1 à 0,55 Ω, trois rendements de 80 à 90 % et trois charges de 762, 858 et 1 030 mA. Calcul statique de la racine haute avec courant égal à 59 mA auxiliaires plus puissance de sortie divisée par rendement et tension d’entrée. Sur 216 points, 28 passent sous 2,3 V. Le classement porte uniquement sur la condition de tension pour la spécification de 2 A. Les points ne sont pas équiprobables.

À 858 mA, 85 % et 0,55 Ω, le calcul donne 2,403 V pour 3,2 V à vide, 2,087 V pour 3,0 V et 1,901 V pour 2,9 V. Dans ce dernier cas le pack devrait fournir environ 1,82 A. Ne pas abaisser la coupure sur cette base. Avec référence idéale de 0,5 V et R9 à 1 %, R10 à 0,1 % donne 3,277 à 3,339 V. R10 à 1 % élargit à 3,252 à 3,364 V. Inclure tolérance de référence, ondulation et délestage avant substitution.

## V1 et V9 – Seuils et réarmement de l’entrée

Les 160 combinaisons extrêmes dans Ponts.csv utilisent les fiches TI TPS25947 SLVSFC9C et TPS63802 SLVSEU9D, caractéristiques électriques. Calcul du seuil par référence multipliée par un plus le rapport haut sur bas, avec terme de fuite de ±100 nA multiplié par la résistance haute. Hypothèse conservative de signes opposés pour le courant de polarisation FB. Les résistances dérivent indépendamment, sans ajout de coefficient thermique ni vieillissement. Référence UV et OV de 1,183 à 1,223 V en montée et 1,076 à 1,116 V en descente. FB en modulation PWM de 0,495 à 0,505 V.

- Montage actuel. UV monte entre 4,120 et 4,277 V et descend entre 3,747 et 3,903 V. OV monte entre 5,288 et 5,491 V et descend entre 4,810 et 5,011 V. FB donne 3,193 à 3,424 V en sortie avec R9 à 1 % et R10 à 0,1 %.
- Variante à 1 %. UV monte entre 4,068 et 4,332 V et descend entre 3,700 et 3,953 V. OV monte entre 5,215 et 5,569 V et descend entre 4,743 et 5,082 V. FB donne 3,169 à 3,450 V. Ces bornes statiques ne s’additionnent pas directement aux crêtes de commutation.

USB.cir croise quatre limites hautes et quatre limites basses avec deux types de retour. Combinaisons de stress indépendantes, sans distribution statistique. Sur 32 cas, huit coupent dès 5,25 V et tous coupent à 6 V. Seize restent bloqués au retour à 5 V. Tous retrouvent l’autorisation après passage à 4,6 V puis 5 V. Cette excursion est un stimulus de laboratoire. L’état mesuré est une permission logique, sans prédiction du délai ni du courant de sortie.

À 7 ms, l’événement représente un disjoncteur déjà déclenché. Pour le TPS259474L, les défauts verrouillés demandent VIN à zéro ou EN/UVLO sous VSD. Les seize retours après passage à 3,2 V restent inhibés, les seize avec passage à zéro autorisent la reprise. Distinguer cette réinitialisation de la récupération OVLO selon la fiche TI, sections sur la récupération et les défauts verrouillés. Aucun calcul de la tenue énergétique au court-circuit. Ne pas injecter ces tensions sur le produit équipé.

Conserver R17 et R18 à 0,1 % pour la comparaison. À 5,25 V la marge basse ne vaut que 38 mV. Pour une reprise garantie à 5 V et une coupure au plus à 5,5 V si ce plafond est retenu, le facteur du pont devrait dépasser 5 / 1,076 soit 4,647 et rester sous 5,5 / 1,223 soit 4,497. Impossible par changement de résistances seul, même sans leurs tolérances. Décider si le débranchement est requis après défaut ou sélectionner une autre hystérésis. Vérifier la tension admissible en aval et le transitoire réel avant toute substitution.

## V1 et V2 – Partage entre recharge et service

Budget.csv contient 504 bilans statiques. La fiche X-Powers v1.4, sections 6.5.3.2 et 6.5.3.3, distingue la régulation en tension et la limite d’entrée du registre 0x16. Le chargeur linéaire est spécifié jusqu’à 1 A. Le réglage à 1,5 A concerne l’entrée totale. La fiche indique 350 à 500 mA au réglage de 500 mA, et ±20 % pour la charge à 800 mA et 25 °C. Les extrêmes de 640 et 960 mA sont inclus. La priorité donnée au système dans le calcul est optimiste. Le modèle ignore la dynamique de la boucle, le câble, les dispersions du disjoncteur et la régulation thermique.

Pour 858 mA sur le 3,31 V avec rendement de 85 % et 59 mA auxiliaires, le système demande environ 770 mA à VSYS de 4,7 V et 874 mA à 4,1 V. Avec 800 mA de charge demandée, on atteint respectivement 1,570 et 1,674 A avant limitation. Un plafond à 1,5 A peut encore dépasser le seuil nominal de 1,307 A de U2. À 900 mA réellement disponibles, il resterait au mieux 130 ou 26 mA pour charger. À 350 mA, le déficit système atteint 420 ou 524 mA même sans charge. La batterie doit prendre le relais ou il faut délester. Sans pack apte à fournir la différence, inhiber l’acquisition. Un budget de courant ne vaut jamais permission de tirage sur USB.

Le TPS259474L est un disjoncteur et ne régule pas chaque pointe à 1,307 A. Le tableau TI ne donne pas les deux bornes garanties pour R3 de 2,55 kΩ. Mesurer le délai et le seuil bas réel avec les tolérances, puis fixer la limite de l’AXP sous ce seuil et sous le courant permis par la source. Vérifier également l’état avant première écriture et la tenue thermique du chargeur linéaire.

## V2 – Bobine de conversion

Bobine.csv applique les équations 1 et 2 de TI TPS63802 et la marge recommandée de 20 % à 48 combinaisons en élévation de tension. Point typique de fréquence de 2,1 MHz de la fiche en mode forcé à vide et 2,3 V, réduit aussi à 1,68 MHz par hypothèse de sensibilité. La fréquence en charge reste à mesurer. Inductance de 470 ou 376 nH, rendement de 80 ou 85 %. En prenant 1,9 V, 80 %, 376 nH et 1,68 MHz, le courant de saturation visé vaut 3,011 A à 858 mA et 3,460 A à 1,03 A. Le catalogue JLCPCB C882980 archivé dans P1-Appro mentionne 4 A de saturation et ±20 %. Vérifier la courbe sous polarisation, le courant efficace admissible et la température sur la fiche Murata puis sur carte. Ne pas assimiler la saturation au courant de sortie disponible.

## V2 et V7 – Pointe simultanée et extinction du convertisseur

Charge.cir utilise le macromodèle à commutation TPS63802_TRANS adapté dans Sequence, avec fonction XNOR adaptée et avertissements LTspice sur le coefficient de diode interne. À 27 °C, la charge de sortie passe de 65 à 858 mA vers 495 µs. Elle regroupe 762 mA pour le calcul et la signalisation et 96 mA équivalents pour le cœur. Le régulateur du cœur est simulé séparément dans Camera. Les 54 mA caméra en amont sont inclus dans les bilans statiques. La source imposée passe de 4,7 à 2,16 V entre 530 et 570 µs via 30 mΩ. La bobine vaut 470 nH avec 40 mΩ. DCDC1 est supposée disponible à 3,135 V. Ce test ne simule ni la boucle complète de l’AXP ni la batterie en temps réel.

Le journal et la courbe concordent. Entrée minimale 2,101 V. Sortie minimale 3,168 V entre 490 et 610 µs, maximum global 3,463 V, crête dans L1 de 2,713 A. PG reste haut pendant la transition. La plage du module est respectée sur le point de mesure du convertisseur dans ce cas. Contrôler aussi les pertes jusqu’au module, les tolérances, la température et une déconnexion brutale de charge. La pointe couvre seulement une courte durée sous 2,3 V.

À 610 µs la commande est retirée. Dès 612 µs EN reste sous 32 mV. La sortie passe sous 0,4 V environ 282 µs après la commande et atteint 38 mV à 1,2 ms. La charge reste connectée avec un courant décroissant sous 2,8 V. Ce temps ne s’applique donc pas à un processeur qui se déconnecte immédiatement. Voir Vidange pour le cas à vide.

## Relecture et reproduction

Au total, 131 cas LTspice dont les 24 essais thermiques non exploitables du LDO, et 928 calculs statiques. Les CSV des six bancs utilisent les unités SI, sauf indication explicite dans leur en-tête. Les fichiers .cir et journaux .log sont dans Cyclope-P1F/Complement. Lancer LTspice en mode batch dans ce répertoire avec Camera, Verrou, Vidange, Inhibition, USB puis Charge. Les bibliothèques locales doivent rester dans ce répertoire. Les fichiers bruts restent sur la tour. Pour reproduire les CSV, lancer avec Python 3 les scripts bilan, commutation, marge, ponts, budget et bobine. Depuis la racine Codex-Tour avec les sources P1 à P1F, actualiser.py régénère uniquement Documents-R2 depuis la révision initiale, html_r2.py crée la lecture accessible et verifier.py contrôle les liens et l’archive. Reporter tout changement pérenne dans les sources de génération et relire le résultat.
