# Cyclope GEN3 · Décision d’architecture P1G

**Revue indépendante du 30 décembre 2026 · Banc uniquement · Conception proposée**

Je retiens le monobloc comme hypothèse d’intégration et je recommande une carte d’essai à charge autonome, verrou externe et rails caméra fixes. **Suspendre le gel du PCB et de la coque. Garder la caméra débranchée sur P1E.** Aucun essai porté avant qualification électrique, mécanique et thermique.

Le câble doit pouvoir alimenter le chargeur sans donner d’ordre de marche. Un défaut doit couper la puissance immédiatement et supprimer toute demande mémorisée. Les deux propriétés nécessitent des essais séparés.

## Les quatre décisions qui changent la carte

|Priorité|Constat indépendant|Décision proposée|
|---|---|---|
|1 · Arrêt|Après une coupure de 20 ms pendant le démarrage, le 3,3 V simulé revient 9 fois sur 9. Avec USB seul le banc dédié ne produit aucun départ.|Séparer la mémoire de marche de la charge, remettre la marche à zéro sur défaut et imposer un relâchement.|
|2 · Capteur|J2 reçoit trois sorties programmables. Un superviseur avec délai laisse passer le premier pic. Le logiciel configure 16 signaux différemment.|Régulateurs fixes séquencés, isolation dans les deux sens et profil de carte vérifié avant tout flash.|
|3 · Chaleur|À 35 °C, le meilleur cas de l’étude de deux heures à 511 mA atteint déjà 45,1 °C en face avant. La température de peau reste inconnue.|Financer d’abord le prototype thermique fermé et instrumenté. Donner à la protection thermique autorité sur la marche et la charge.|
|4 · Intégration|Écart de 1,5 mm sur la largeur réservée au PCB, deux commandes absentes de la maquette P1, port exposé aux liquides.|Utiliser une ossature commune, un compartiment sec et deux fixations en miroir. Conserver un repli à deux modules.|

## Configuration examinée

La référence de travail est le dossier local Codex-Tour. Le matériel P1E porte encore le nom de fichier P1A. La spécification P1F R3, le complément R2 et le banc TPS3424 R4 décrivent des évolutions distinctes. La carte ne contient pas encore le verrou R4. Les essais de cette revue portent sur ces modèles et sur des variantes nouvelles.

|Élément|Référence et usage|
|---|---|
|Électronique|Cyclope-P1E/Dossier, KiCad 9.0.8. Empreintes numériques dans KiCad/SHA256.txt, netlist XML, ERC, DRC avant et après remplissage sur copie.|
|Système|Cyclope-P1F/Documents-R3 et Simulations/TPS3424. Exigences, AMDEC, allocation et résultats antérieurs dans Entrees.|
|Historique Git|CYCLOPE_GEN3_HW, 5bb33ab local, origine 570cf1d lors du contrôle. La version v05 à deux boîtiers sert de repli.|
|Embarqué|Copie ESP32CAMSW 756007d. Le profil de broches extrait est dans Entrees/profil.h.|
|Mécanique|Copie 3D 2a386bf, SolidWorks et STL historiques. Maquette monobloc séparée Cyclope-P1.blend et masses.csv. Réseau thermique issu de Cyclope-Thermique.|
|Limite|Aucun changement des sources de conception, aucun flash, aucune mesure physique, aucun classement IP, aucune homologation.|

## Architecture fonctionnelle proposée

**Chemin de puissance** — USB-C orienté vers le bas → protection du port → disjoncteur et rampe → chargeur avec partage d’énergie ↔ pack 1S protégé. Sortie système → TPS63802 → 3,3 V ESP32 → trois régulateurs fixes séquencés → module caméra. Le pack alimente aussi le domaine permanent, via une protection et une alimentation adaptées. Prévoir un chemin isolé depuis USB protégé pour le service sans pack.

**Chemin de commande** — La charge fonctionne seule. Un superviseur sous tension permanente surveille les sources, le bouton et les défauts. La sortie de marche commande le convertisseur. Une seconde autorisation commande l’optique. Ni VBUS, ni le démarrage du PMIC, ni PG, ni la remontée de la batterie ne peuvent créer une demande. La surveillance de chaque rail reste valide quand le processeur est arrêté.

**Fonctions retirées ou déplacées** — Supprimer l’utilisation d’ALDO4 comme ordre de marche, l’alimentation directe des trois rails caméra par défaut usine et le maintien obligatoire par logiciel dès la première demi-seconde. Réserver la commande de marche à SW1. Garder SW2 et SW3 pour l’interface. Ajouter le refus des données périmées, un retour local accessible et le service volontaire. Pas d’infrarouge en V1.

## F1 et F2 · Choix du gestionnaire d’énergie

Le point manquant pour P1E est le profil usine du composant livré. La [fiche AXP2101 v1.4](https://raw.githubusercontent.com/lewisxhe/XPowersLib/master/datasheet/AXP2101_Datasheet_V1.4_en.pdf) décrit aux pages 19–20 des démarrages configurables sur VBUS, batterie, IRQ ou franchissement de 3,3 V en charge. 0x20 indique la cause en lecture seule. 0x26 vise le sommeil. Le tableau 0x22 distingue activation de l’arrêt long et choix arrêt ou redémarrage. Vérifier la divergence avec le texte par lecture et essai. 0x12 bit 3 peut couper le BATFET sur batterie seule à l’arrêt. Ne pas dépendre exclusivement de VSYS pour détecter un appui.

|Option|Avantages|Conditions et coût technique|
|---|---|---|
|A · Conserver AXP2101 sous conditions|Jauge, charge à découpage, intégration et télémétrie existantes dans le circuit.|Obtenir le profil OTP par lot, vérifier démarrage sans logiciel, BATFET, sorties inutilisées, TS, bus et courant USB avant CPU. Verrou externe obligatoire.|
|B · Référence de banc proposée|[BQ24074](https://www.ti.com/lit/ds/symlink/bq24074.pdf) autonome avec PowerPath et [MAX17048](https://www.analog.com/en/products/MAX17048.html) sur le pack protégé. L’ESP lit la jauge et les sorties CHG et PGOOD.|Deux circuits et charge linéaire. À 5 V, 3,2 V batterie et 300 mA, environ 0,54 W dans le trajet de charge hors autres pertes. Tester la durée de charge et la température en coque fermée.|
|Repli à deux boîtiers|Répartir la masse et les sources chaudes si le monobloc échoue.|Refaire chute de câble, connexion humide, protections des deux bouts et liaison de télémétrie. Réserver un interconnecteur détrompé dédié si bus propriétaire. Éviter un I²C brut sur une prise USB-C accessible.|

Avec B, câbler EN1 et EN2 bas par défaut pour le mode USB100 et interdire la charge si la source, la sonde ou le pack ne sont pas valides. Une logique autonome peut sélectionner un courant supérieur une fois la capacité de la source établie. Vérifier temporisation de sécurité, valeur ISET, fin de charge, reprise, températures et polarité des sorties. Une jauge fournit une estimation de charge. Déduire l’état de chargeur de CHG, PGOOD et du diagnostic de défaut, en distinguant « inconnu » de « plein ». L’application annonce la jauge, la présence du câble et la charge au démarrage puis à chaque changement. En arrêt intégral, prévoir un indicateur autonome sur demande si nécessaire. Une annonce via le téléphone à ce moment exigerait un canal actif supplémentaire.

Pour A, contrôler 0x18.1, 0x50.4, 0x62, 0x63 et 0x64 sur lots représentatifs avant toute écriture. Vérifier matériellement la CTN ouverte et court-circuitée, le courant à froid et à chaud et la terminaison. Le défaut 0x16 = 100b fixe une limite à 1,5 A, supérieure au disjoncteur nominal. Cette valeur ne prédit pas le courant réellement tiré. Si la charge à froid sans CPU ne peut être rendue sûre par le câblage et le profil garanti, écarter A.

**Conversion** — Pour un seul pack 1S traversant 3,3 V, conserver un seul [buck-boost TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf). Une élévation à 5 V suivie d’un abaissement ne se justifie pas en monobloc. À 858 mA sur 3,3 V, 90 % de rendement, 3,5 V à vide et 220 mΩ série, le calcul à puissance constante donne 3,290 V et 956 mA côté source. Il faut caractériser la résistance réelle du pack vieilli et du chemin de protection. Le seuil exploratoire de 3,2 V doit être défini sous charge et assorti d’une hystérésis.

**Conversion rejouée sous LTspice** — Charge.cir reproduit le modèle transitoire TI à 27 °C avec une charge portée à 858 mA et une source tombant de 4,7 à 2,16 V. Creux de 3,168 V, maximum de 3,463 V et pointe de 2,713 A dans L1, identiques au journal antérieur aux arrondis près. Les avertissements numériques sur les diodes et le temps très court passé à basse tension limitent la conclusion. Vérifier DFE201610P-R47M=P2 à chaud, courant de saturation, marge de régulation au module et retrait brutal de charge. Ne pas utiliser cette simulation pour valider l’arrêt à vide.

## F7 et F8 · Verrou, arrêt et retour volontaire

|État|Entrée autorisée|Sorties et condition de sortie|
|---|---|---|
|Repos ou charge seule|Mise sous tension, câble, bouton déjà fermé, remise à zéro|RUN et caméra à zéro, reset imposé. Attendre sources valides et bouton relâché stable 100 ms.|
|Armé|Appui neuf de 1 s à essayer|Mémoriser RUN une fois et consommer l’armement. Un appui maintenu ne peut pas déclencher deux actions.|
|Démarrage|RUN et source suffisante|Activer U3. Exiger PG puis tension valide au module dans un délai borné. Libérer EN de l’ESP, puis attendre autotest et acquittement. Caméra toujours coupée.|
|Marche|Acquittement et rails valides|Autoriser séquence caméra. Un nouvel appui peut ouvrir l’arrêt normal. Temporisation matérielle d’arrêt indépendant à 6 s sur geste distinct, valeurs à tester.|
|Arrêt normal|Ordre utilisateur|Interdire trames, couper horloge et isoler, éteindre les rails, libérer RUN, décharger, réinitialiser. Délai maximal matériel même si le logiciel se bloque.|
|Défaut|Défaut actif, PG perdu après validation, timeout, surchauffe ou chute alimentation|Couper sans attendre le logiciel, mémoriser l’interdiction et annuler RUN. En cas de danger commun, inhiber aussi la charge. Aucune reprise avant disparition, relâchement stable puis nouvel appui.|
|Service|Cavalier de banc, câble autorisé et geste volontaire|Maintien indépendant du firmware, BOOT et reset accessibles, caméra isolée. Alimentation dimensionnée ou émulateur de pack requis. Retrait du cavalier ou du câble ramène au repos.|

Les seuils proposés ne sont pas des décisions ergonomiques. Réaliser une bascule de marche avec effacement asynchrone prioritaire, une mémoire d’armement après relâchement, un superviseur de mise sous tension et une voie rapide de coupure. Rappel passif de EN bas. Les conditions valides autorisent activement sa montée. Ne pas utiliser un drain ouvert flottant comme preuve de validité. Un PG issu de la sortie ne doit jamais être exigé pour créer cette même sortie. Un autre défaut apparaît dans BoutonBloque.csv. Si l’on attend un nouveau geste pour arrêter, un bouton coincé dès le départ peut laisser RUN actif indéfiniment. Ajouter une limite de 3 s au geste initial. Sur les trois durées de 3, 6 et 10 s, la variante annule RUN sans second départ. Garder la caméra inhibée jusqu’au premier relâchement. Cette limite provisoire doit être testée avec les utilisateurs.

**Résultat discriminant** — Le [TPS3424](https://www.ti.com/lit/ds/symlink/tps3424.pdf) ignore KILL pendant tSINT + tKILL après tSP sur la version verrouillée. Le modèle R4 à 330 pF et 4,7 nF déclenche vers 139 ms et traite l’appui long vers 1,98 s. Maintenir le bouton pour allumer peut donc démarrer puis éteindre. La fenêtre nominale de 550 ms peut tomber à 495 ms dans l’étude et débute avant la stabilisation du 3,3 V. Avec 520 ms de réponse simulée, R4 tient 6 cas sur 9. Une carte vierge ne tient pas. Réserver ce composant au traitement de bouton si son chronogramme convient après essais. Éviter d’en faire l’unique verrou.

|Banc LTspice|Résultat mesuré dans le modèle|Portée|
|---|---|---|
|Cable|0/9 démarrage sans appui, 0/9 retour après arrêt, EN sous 33 mV après arrêt dans les fenêtres observées.|Séquences USB et batterie imposées, sources et rail idéaux.|
|Temoin|Défaut de 20 ms à 450 ms, reprise 9/9, dont 6/9 encore en marche à la fin. À 940 ms, reprise 0/9.|La commande de coupure externe cesse alors que la demande reste active.|
|Memoire|0/9 reprise à chacun des deux instants.|Mémorisation idéale sur toute la fenêtre. La variante prolonge le principe du verrou R2.|
|Coupure|Avec délai de capture variable, 6 impulsions sur 24 échappent au verrou.|Défauts de 0,1 à 100 µs, constantes de 0,1 à 10 µs et deux capacités. Le réarmement est imposé à 19 ms pour le test électrique.|
|Vidange|De 3,6 à 0,4 V sur 60 µF, 13,18 ms sous 100 Ω et 13,18 s sous 100 kΩ.|Prévoir une décharge commutée, vérifier impulsion de 36 mA, tolérances, courants parasites et absence de conflit à la reprise.|

Séparer la coupure rapide et la capture durable. Une impulsion détectée doit être allongée au-delà du pire temps de capture de la bascule. Spécifier largeur minimale détectable, propagation, seuils et fonctionnement à tension descendante. Un simple condensateur de maintien ne doit pas conserver une demande de démarrage après perte d’alimentation.

**Vérification de la correction** — Etirement.cir ajoute à Coupure.cir une capture supposée de 10 ns et une décroissance de constante 30 µs, soit environ 21 µs au-dessus de la demi-amplitude. Résultat sur les mêmes 24 cas, zéro retour prématuré, rail résiduel au plus 194,1 mV après 17 ms de décharge, relance dans les 24 cas sur ordre distinct. Ce circuit comportemental représente une exigence de temps. Il ne valide ni une référence physique ni la détection d’une impulsion plus courte. Le modèle d’états teste séparément 18 combinaisons de relâchement et persistance du défaut.

## F1 · Protections de l’entrée et du pack

**Port USB-C** — Maintenir des chemins ESD courts entre connecteur et masse avec vias dédiés. Vérifier D1 et D2 sur D+/D− pour capacité et qualité du signal, D3 et D4 sur CC pour tolérance au contact accidentel avec VBUS. Contrôler l’injection vers l’ESP éteint via ordinateur, UART et sondes. Déterminer le courant autorisé dans les deux orientations du câble avant toute augmentation. Les résistances Rd ne mesurent pas la capacité de la source.

|Danger|Calcul ou limite observée|Modification et preuve requise|
|---|---|---|
|Surtension maintenue|D5 [TPD1E10B06](https://www.ti.com/lit/ds/symlink/tpd1e10b06.pdf) est en amont de U2. Tension de service 5,5 V, avalanche dès 6 V minimum à 1 mA. Environ 10 V typiques à 1 A impulsionnel.|Une coupure aval ne soulage pas D5. Fixer la faute soutenue admissible, choisir protection amont qui la supporte en continu et limite l’impulsion sous les limites du maillon le plus faible. Coordonner avec fusible série pour D5 en court-circuit, tester courant faible persistant et température du port.|
|Insertion|C36 de 220 nF est directement exposé. Dans 27 cas RLC sans écrêtage, les maxima séparés atteignent 10,23 V et 5,03 A pour un échelon vers 5,25 V.|Ce sont des sollicitations théoriques avant TVS. Mesurer à J1 et U2 avec câbles courts et longs, sources limitées et rebonds. Ajouter amortissement seulement après identification de la résonance.|
|Aval|C37 de 3,3 nF donne près de 0,606 V/ms, 8,25 ms à 5 V et environ 6,1 mA pour C4 seul. Le réseau VSYS compte 124,2 µF nominaux derrière U1.|Mesurer courant de démarrage, démarrage du convertisseur et reprise de charge séparément. La ligne 134,2 µF du calcul suppose volontairement une rampe commune fictive.|
|OVLO|Avec 34,8 kΩ et 10 kΩ à 0,1 %, fuite ±100 nA comprise, seuil montant 5,288 à 5,491 V et descendant 4,810 à 5,011 V.|38 mV au-dessus de 5,25 V et 9 mV sous 5,5 V, limite de fonctionnement de l’AXP. À 5,00 V, la reprise après faute reste incertaine. Qualifier délai et dépassement, ou choisir un seuil plus précis avec hystérésis adaptée.|
|Surintensité|[TPS259474L](https://www.ti.com/lit/ds/symlink/tps25947.pdf) avec 2,55 kΩ, disjonction nominale proche de 1,307 A. Comportement distinct en rampe et en marche.|Garder une marge sur le minimum garanti. Mesurer le pic de court-circuit à chaud et le temps de disjonction. Distinguer récupération OVLO et réarmement après surintensité par coupure d’entrée ou commande EN/UVLO conforme.|
|Cellule|U2 ne voit pas le courant venant de BAT. Un court-circuit de VSYS peut subsister câble retiré.|Pack qualifié avec protection surcharge, décharge profonde et court-circuit, CTN au contact et coordination avec fusible. Vérifier polarité de J3 sur les deux moitiés, absence de recharge si sonde invalide et courant maximal du pack avant logiciel.|

La limite absolue VBUS de l’AXP est de 12 V. Elle ne sert pas de consigne. Le délai OVLO de U2 de 1,2 µs typique ne borne pas le pic transféré. Le balayage USB historique croise artificiellement des seuils montants et descendants, dont des résistances à 1 %. Ses huit déclenchements sur 32 à 5,25 V ne constituent pas huit défauts de la nomenclature P1E. Le nouveau calcul OV.csv utilise la tolérance effectivement spécifiée.

## F3 · Caméra et alimentations

Sur la netlist, J2.10 vient de U1.16 ALDO3 pour le cœur, J2.4 de U1.19 ALDO2 pour l’analogique et J2.11 de U1.18 ALDO1 pour les entrées-sorties. Aucune barrière ne protège contre une mauvaise consigne initiale. **Ne jamais utiliser le vrai capteur comme charge d’essai.**

1. Obtenir le plan signé de la variante [IADIY DCM3M120M7](https://www.iadiy.com/dvp-esp32-camera-module-ov3660), côté des contacts, repère 1, présence du régulateur interne, limites aux broches et tension de J2.11. Geler une seule variante de VIO, 1,8 ou 2,8 V après confirmation.
2. Alimenter le cœur par 1,5 V fixe, AVDD par 2,8 V fixe, VIO par sa valeur confirmée. Utiliser des sorties par défaut bloquées. Vérifier la marge de chute des [TLV755P](https://www.ti.com/lit/ds/symlink/tlv755p.pdf) à 3,0 V d’entrée, à chaud et sous charge réelle. Seuls 200 mV restent disponibles pour 2,8 V. Éviter les sources en parallèle.
3. Mettre un interrupteur de sécurité séparé après chaque régulateur vulnérable, une limitation de courant et une surveillance de fenêtre mesurée au connecteur. Décharger hors tension. La surveillance doit pouvoir couper si le régulateur est en court-circuit. Valider aussi les entrées de mesure hors alimentation.
4. Si DVDD est externe, suivre la [séquence OV3660 §2.4.2](https://core-electronics.com.au/attachments/localcontent/2c067b2856a6ecd6a84d05cd289e449a_191824666f7.pdf#page=27). Stabiliser DOVDD puis AVDD puis DVDD, garder PWDN haut et RESETB bas. Attendre au moins 5 ms, abaisser PWDN, attendre au moins 1 ms et libérer RESETB. Attendre au moins 20 ms avant SCCB et fournir XCLK depuis au moins 2 ms. Revalider sur module. Les temporisations démarrent aux tensions stables.
5. Adapter les niveaux D0–D7, PCLK, VSYNC et HREF vers l’ESP. Adapter XCLK, RESET et PWDN dans le sens opposé. Pour SCCB, utiliser un chemin compatible drain ouvert. Vérifier courant hors tension et temps de propagation à la cadence réelle. Isoler avant extinction, avec niveaux de repos définis localement.

**Ce que révèle la simulation** — Les 12 cas Camera à 27 °C donnent 1,495 à 1,516 V sur le cœur nominal. Le modèle impose un incident à 3,3 V sur les deux autres sources, avec détection RC de constante 1 µs. Les pics montent à 3,096 V analogique et 3,101 V logique, voire 2,624 V pour une logique visant 1,8 V. Le retour par un signal passe de 129 mV environ à moins de 0,51 mV avec isolation modélisée. Les autres signaux restent à vérifier individuellement.

Le banc initial ne court-circuite pas le régulateur du cœur. Le calcul complémentaire CourtCore borne l’excursion par I × Δt / C dans un modèle à courant excédentaire constant. En partant d’un seuil fictif à 1,540 V avec 2,2 µF effectifs et 0,5 A en excès, il reste **154 ns** avant le plafond de conception de 1,575 V. Le délai total inclut comparateur, logique et ouverture. Sans limite de courant garantie et capacité effective minimale, ne créditer aucune barrière de protection sur le premier front. Vérifier aussi la tension minimale de 1,425 V au capteur pendant les transitoires.

## F4 · Logiciel et fraîcheur du service

|Interface|Broches P1E extraites|Action|
|---|---|---|
|D0 à D7|GPIO 4, 5, 6, 7, 15, 16, 17, 18|Générer le profil depuis la netlist validée. Le firmware actuel pilote XCLK sur 5, qui est D1 sur P1E.|
|XCLK, PCLK, VSYNC, HREF|11, 8, 10, 9|SW2 et SW3 occupent 1 et 2, actuellement considérés comme signaux vidéo par le logiciel.|
|SDA/SCL caméra, PWDN, RESET|14, 21, 13, 12|Réactiver les deux contrôles désactivés dans le profil historique.|
|SDA/SCK gestionnaire, PG|47, 48, 40|R12 et R13 à 2,2 kΩ vers V33. Vérifier les niveaux et les injections du bus AXP, caractérisé à 1,8 V. IRQ s’arrête au point de test. Prévoir lecture périodique ou entrée isolée.|
|Retour utilisateur|GPIO38 pilote la LED|Ajouter une confirmation non visuelle pour le mode hors liaison. Budgéter son courant et éviter les vibrations pendant l’exposition.|

**Compilation effectuée sans flash** — Le script de la branche valide la version 0.1.0 puis compile pour ESP32-S3, cœur 4.0.0, PSRAM OPI, flash 16 Mo. Le programme utilise 1 269 324 des 1 310 720 octets de la partition, soit seulement 41 396 octets libres. Les variables globales utilisent 60 860 octets. Deux avertissements demeurent, HTTP_ANY redéfini et commentaire multiligne à la ligne 48. Revoir les partitions et la récupération avant ajout des services. Le profil de broches échoue au contrôle de compatibilité malgré cette compilation réussie.

Démarrer la surveillance et le traitement des commandes avant toute attente réseau. Remplacer la connexion bloquante par une machine d’états bornée. Unifier les chemins HTTP XGA et HTTPS recadré. Effectuer le recadrage 640 × 640 sur l’ESP et transmettre la zone réellement utilisée par YOLO. Contrôler la perte de champ sur mire et mesurer PSRAM, durée de capture, conversion et compression. La pause de 200 ms après traitement rend 5 images/s soutenues inaccessibles sur ce chemin.

Le modèle Radio utilise un coût hypothétique de traitement de 40 ms et des tailles JPEG décimales de 10, 30 et 60 ko. Une image de 30 ko à 5 images/s exige déjà 1,2 Mbit/s de charge utile moyenne. En traitement série il faut 1,5 Mbit/s pendant les 160 ms restants. À 10 images/s il faut 4 Mbit/s pendant 60 ms. Garder BLE pour commandes et états tant que la mesure de débit utile et d’énergie par image fraîche ne valide pas le flux complet. Relever médiane et 95e percentile sur scènes texturées.

Associer à chaque image session, compteur et temps de capture. Borner l’écart d’horloge, supprimer les doublons, vider la file à la reconnexion, ne conserver que la dernière image et revérifier l’âge avant restitution. Les six événements de Fraicheur.csv utilisent 500 ms comme hypothèse d’essai. À expiration sans nouvelle trame, le récepteur doit alerter même si plus aucun paquet n’arrive. Le test Silence vérifie la perte à 710 ms et à 1 910 ms au pas de 10 ms et le rejet d’une ancienne session à 1 100 ms. La perte d’image ne signifie jamais que la voie est libre.

## F5 · Dissipation, autonomie et sécurité de contact

Le modèle LTspice antérieur représente quatre températures, carte, face avant, arrière et batterie. Il traite 20 min à 511 mA, 60 s à 1,066 A, repos puis régime réduit sous 3,7 V. Les 18 simulations rejouées donnent des maxima de face avant compris entre 38,5 et 69,1 °C. La carte et la cellule sont des nœuds équivalents. Le réseau ne représente ni la peau, ni les cheveux, ni les détails du joint.

J’ai prolongé le réseau à charge continue sur 7 200 s par intégration indépendante au pas de 0,5 s, en contrôlant le bilan de puissance final. Les 54 combinaisons explorent trois montages, trois échanges avec l’air, deux ambiances et trois courants. Le mode 2 suppose un meilleur couplage et 60 % de surface d’échange avant supplémentaire, à justifier dans le volume disponible.

|À 35 °C, mode 2, échange de 13 W/m²/K|Face avant|Arrière|Pack|Capacité pour 2 h avec 80 % utilisables|
|---|---:|---:|---:|---:|
|250 mA|42,3 °C|39,2 °C|40,2 °C|625 mAh|
|350 mA|45,3 °C|41,0 °C|42,4 °C|875 mAh|
|511 mA|49,9 °C|43,8 °C|46,1 °C|1 278 mAh|

Au même courant de 511 mA, tous montages confondus à 35 °C, la face avant atteint 45,1 à 68,5 °C. Un pack de 1 200 mAh ne tient que 1 h 53 dans cette hypothèse. Un pack de 1 600 mAh atteindrait 2 h 30. Pour 4 h, ce dernier impose 320 mA moyens ou moins. Les 80 % représentent une réserve globale supposée. Mesurer l’énergie réellement disponible à froid et en fin de vie sur le profil complet. **Un arrêt thermique avant 2 h est un échec du service nominal.**

**Essai de panne de sonde** — À titre de simulation, réduction de 511 à 200 mA dès 41 °C et coupure autonome à 43 °C. Sur le cas central en mode 2, la réduction maintient la face avant vers 41,4 °C. Avec CPU bloqué, la coupure intervient à 152 s et la température atteint encore 43,12 °C après inertie. Une sonde ouverte ou en court-circuit interdit immédiatement le départ dans le modèle. Une valeur bloquée mais plausible de 35 °C laisse la température monter à 49,9 °C. Ajouter une deuxième information indépendante, vérifier la cohérence avec la puissance et tester une sonde décollée. **Ces températures d’intervention exploratoires ne sont pas des limites de sécurité pour la peau.**

Allouer la surveillance au contact côté tempe, à la cellule et au port. Évacuer les pertes côté extérieur, limiter la conduction vers la cellule et la peau, écarter le métal de l’antenne. Essayer à 25 et 35 °C, coque fermée, dans les deux orientations, avec cheveux simulés et air calme. Définir les limites par matériau, durée, tolérances, inertie et spécification de cellule avant toute validation. Le repli à deux modules est justifié si les 2 h, la température, la stabilité ou la radio ne passent pas simultanément.

## F6 et F8 · Encombrement, eau et vibrations

**Interfaces** — La maquette P1 réserve 42 × 19 mm et la carte utilise 42 × 20,5 mm sur l’axe médian du tracé de découpe. L’enveloppe calculée avec le trait fait 42,05 × 20,55 mm. Reprendre le STEP assemblé après ajout des protections. En alignant le bord gauche à x = 9 mm comme sur P1, les centres projetés de SW1, SW2 et SW3 sont à x = 40, 33 et 26 mm, contre un poussoir à x = 46 mm dans le modèle. J1 est à x = 45 mm. Les hauteurs dépendent du repère de montage. Vérifier la face d’accouplement et le débattement réels. La largeur réservée au PCB est insuffisante, sans préjuger de la largeur extérieure finale.

**Eau et sueur** — Préférer un connecteur inférieur avec étanchéité de traversée, bouchon captif et séparation du volume sec. Une prise standard exposée doit disposer de son propre logement drainé, sans trajet vers la carte. Prévoir vitre périphérique étanche, joint continu à butées de compression, membrane unique au-dessus des commandes et fixations hors du volume sec. Tester sueur, condensation et projections après vieillissement sur factice inerte. Charge hors port à sec. À 5,25 V un chemin résistif humide de 100 Ω dissiperait localement 276 mW pour seulement 52,5 mA, bien en dessous du seuil de disjonction. Le risque existe même si la puissance aval est coupée.

Exemple de tolérancement du joint, à confirmer selon matériau, gorge, remplissage, compression rémanente et planéité. Pour une section de 1,00 ± 0,05 mm et une gorge de 0,78 ± 0,06 mm, la compression varie de 11,6 à 31,4 %. Deux coins sur neuf sortent de la plage de travail hypothétique de 15 à 30 %. En maîtrisant la hauteur assemblée à 0,775 ± 0,025 mm, les neuf cas donnent 15,8 à 28,6 %. Tester les butées et la répétabilité de fabrication. Cela ne démontre aucune étanchéité.

**Vibrations et ergonomie** — À 44,55 g et 11 mm de déport, le couple transversal atteint 14,4 mN·m à 3 g en quasi-statique. Pour un oscillateur à un degré de liberté à la résonance avec amortissement supposé de 5 %, le facteur de transmission atteint 10,05. Ce scénario de sensibilité ne prédit pas la fréquence de la monture. Relever les accélérations réelles, mesurer les modes sur trois axes et corréler glissement, angle sur mire, continuité nappe et pertes de trames. Ajouter une butée antirotation, une reprise d’efforts du câble sur l’ossature et un dégagement du pack gonflé selon son fabricant.

Comparer deux clips en miroir gardant l’optique verticale, le port vers le bas et la face chaude vers l’extérieur. Tester en priorité trois reliefs distincts sur le dessus, marche en retrait. Comparer à une commande latérale sur maquettes passives pour gauchers et droitiers, avec mesures de course, effort et déplacement de visée. Évaluer les confirmations tactiles ou sonores en perte de réseau.

## F9 · Schéma, essais de fabrication et approvisionnement

Le DRC après remplissage des zones sur copie est vierge, sans pastille non reliée. L’ERC conserve **10 erreurs** sur U1, quatre paires FB/LX et les broches 32 GPIO1 et 35 SW. L’absence de marqueur est un constat, pas la preuve que chaque broche doive être câblée. Vérifier l’interprétation du symbole, le profil usine, les inductances et retours nécessaires, SW et VMID. Ne pas les ponter par hypothèse. Documenter les broches réellement inutilisées avant de lever chaque erreur. Si l’AXP est remplacé, refaire ces contrôles sur le nouveau schéma.

P1E présente SW1 vers PWRON, EN du convertisseur via ALDO4 et PG vers GPIO40. Le reset ESP est temporisé par RC. Ajouter test du maintien en reset sous tension insuffisante, supervision au point d’utilisation, accès EN, sortie de verrou, TS, courants des domaines et masses de sonde. Tester l’USB et la récupération filaire sur carte vierge. Isoler les alimentations de programmation. Contrôler impédances USB, boucles de découpage, retours de masse, antenne et distances au diffuseur après modification. Condition de sortie, ERC et DRC expliqués, continuité vérifiée et banc de fin de ligne passé.

|Candidats de banc|Référence catalogue JLCPCB|Réserve|
|---|---|---|
|Charge autonome|[BQ24074RGTR · C54313](https://jlcpcb.com/partdetail/TexasInstruments-BQ24074RGTR/C54313)|Charge linéaire et température à qualifier.|
|Jauge I²C|[MAX17048G+T10 · C2682616](https://jlcpcb.com/partdetail/MAX17048G%2BT10/C2682616)|Valider courbe cellule, compensation thermique et estimation sous appels radio.|
|Régulateurs caméra|[1,5 V · C2867152](https://jlcpcb.com/partdetail/TLV75515PDBVR/C2867152), [2,8 V · C2868951](https://jlcpcb.com/partdetail/TexasInstruments-TLV75528PDBVR/C2868951), [1,8 V · C2877863](https://jlcpcb.com/partdetail/TexasInstruments-TLV75518PDBVR/C2877863)|La tension de la logique reste à confirmer.|
|Bouton à évaluer|[TPS3424A11C13ADRLR · C48705347](https://jlcpcb.com/partdetail/50996833-TPS3424A11C13ADRLR/C48705347)|Fonction de temporisation candidate, maintien et inhibition à garantir séparément.|

Ces pages établissent un référencement. Les quantités assemblables, coûts, délais et alternatives restent à confirmer pour le lot. Aucun achat ni réservation. Le comparateur, le verrou définitif, la protection de port et la mécanique étanche restent à sélectionner après fixation des seuils. Ne pas en déduire un prix public validé à 450 €.

## Ordre de réalisation du cycle en V

1. **Besoins et critères.** Figer pack, variante caméra, plage des sources, durée à 5 images/s, fraîcheur, charge à sec, limites de contact, gabarits de branches et conditions d’exposition. Garder 10 images/s et 4 h comme objectifs distincts.
2. **Architecture et essais unitaires.** Réaliser sur banc trois sous-ensembles séparables, entrée et charge, autorisation et conversion, alimentation et isolation caméra. Commencer sur émulateur de cellule et charges fictives. Comparer A et B avec le même protocole V1/V2/V7.
3. **Intégration.** Mesurer les marges au module, le courant d’arrêt et la première excursion de chaque rail. Injecter une faute avant et après chaque transition, bouton bloqué et carte vierge inclus. Exiger zéro impulsion de marche non commandée. N’autoriser le capteur qu’après V3 électrique.
4. **Logiciel et enveloppe.** Générer le profil GPIO, compiler et vérifier récupération, puis mesurer taille des trames, âge, puissance et autonomie. Utiliser une maquette inerte pour volume, eau et vibrations, puis un mannequin instrumenté pour la dissipation en coque fermée.
5. **Validation système.** Refaire les essais après vieillissement. Exiger deux heures de service nominal avec données fraîches sans sortie thermique, zéro démarrage par câble, arrêt autonome récupérable et tenue bilatérale. L’essai utilisateur accessible suit la levée des risques physiques. Conserver les captures et la révision testée avant de réévaluer les scores AMDEC.

**Décision à l’issue de cette revue** — Autoriser la comparaison sur banc. Le monobloc, la référence finale du gestionnaire d’énergie et la géométrie des joints restent conditionnels. Le verrou externe et la séparation des rails caméra sont communs aux deux solutions.
