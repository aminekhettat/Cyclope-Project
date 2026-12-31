# H16 · Interface OV3660 à DOVDD commuté

**Décision de revue.** Tester quatre résistances de 2,2 kΩ ±1 % reliées uniquement au DOVDD commuté et un tampon MCLK avec désactivation. Garder les onze retours directs comme hypothèse d’essai. La perte d’alimentation ESP, le relâchement de RESETB et les niveaux non garantis à 2,8 V interdisent de figer cette interface.

[Résultats](bilan.txt) · [PCLK simulé](pclk.svg) · [Brochage et longueurs](pistes.csv) · [AMDEC](AMDEC.csv) · [Séquence d’alimentation H14](../14-camera/README.md)

## 1. Affectations et démarrage

|J2|GPIO ESP32-S3|Connexion proposée|
|---|---|---|
|3 SIOD, 5 SIOC|14, 21|SCCB dédié bidirectionnel en drain ouvert, distinct du bus de gestion d’énergie|
|6 RESETB, 8 PWDN|12, 13|Drain ouvert. Niveau bas imposé ou sortie relâchée|
|13 MCLK|11|Tampon trois états alimenté par DOVDD, entrée acceptant 3,3 V|
|19, 21, 22, 20, 18, 16, 14, 12|4, 5, 6, 7, 15, 16, 17, 18|D0 à D7 dans cet ordre, entrées flottantes sans rappels|
|17, 7, 9|8, 10, 9|PCLK, VSYNC, HREF sans rappels|

1. Au repos, bloquer matériellement l’alimentation caméra, désactiver le tampon et tenir GPIO11 bas. Désactiver les rappels internes numériques et RTC, y compris au sommeil. Précharger le latch RESETB bas avant d’activer le drain ouvert. Relâcher PWDN, SDA et SCL. N’appliquer aucun 3,3 V sur ces quatre lignes.
2. Appliquer DOVDD, AVDD, DVDD selon H14. Vérifier PWDN haut et RESETB bas. Après au moins 5 ms de cœur stable, tirer PWDN bas. Démarrer MCLK sans impulsion tronquée. Attendre au moins 1 ms après sortie de veille avant de relâcher RESETB, puis au moins 20 ms avant SCCB et au moins 2 ms d’horloge avant accès.
3. À l’arrêt, annuler les transactions, bloquer la capture, imposer RESETB bas et arrêter MCLK avant de couper le cœur. Relâcher PWDN. Couper ensuite AVDD puis DOVDD. Garder RESETB bas jusqu’à décharge. Vérifier l’absence de pilotage DVP avant de couper l’ESP.
4. Si l’ESP disparaît, prévoir détection matérielle anticipée avec verrouillage du défaut. La commande de secours doit maintenir RESETB bas, inhiber MCLK et éviter PWDN bas pendant une réinitialisation. Un rappel seul ne domine pas un GPIO forcé bas. Vérifier une isolation supplémentaire ou conserver assez d’énergie pour achever l’arrêt. Cette chaîne reste à dimensionner.

Le [capteur](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf) possède un rappel haut sur RESETB et bas sur PWDN. Valeurs non spécifiées. Sur [ESP32-S3](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf), 45 kΩ typiques, impulsions basses de démarrage de 60 µs typiques notamment sur GPIO11 à 14. Ne pas traiter 60 µs comme une borne ni supposer la même impulsion sur GPIO21.

**Écart logiciel.** Dans le témoin 756007d, XCLK est sur 5, SIOD/SIOC sur 8/9 et RESET/PWDN à −1. Les signaux de données diffèrent aussi. Les versions amont consultées du pilote Espressif activent les rappels internes dans [sccb.c](https://github.com/espressif/esp32-camera/blob/master/driver/sccb.c) et [sccb-ng.c](https://github.com/espressif/esp32-camera/blob/master/driver/sccb-ng.c). [esp_camera.c](https://github.com/espressif/esp32-camera/blob/master/driver/esp_camera.c) applique GPIO_MODE_OUTPUT si les broches de commande sont déclarées. Conserver la maîtrise de ces deux GPIO hors initialisation générique, désactiver les deux options pull-up dès la création du bus et contrôler les registres après initialisation, reprise et désinitialisation. Vérifier la version réellement liée et le démarrage automatique de XCLK. [Empreintes des sources consultées](sources.txt).

## 2. Dimensionner les rappels

[192 essais](drainH16.csv) à DOVDD 2,716 V, fuite 1 µA, drain 50 Ω, rappels internes caméra hypothétiques 10/45/100 kΩ ou absents, capacités 15 à 120 pF. Avec 2,2 kΩ, PWDN relâché après la commande atteint au moins 2,211 V sans rappel interne ESP. RESETB tiré bas vaut environ 73 mV avec 10 kΩ internes. Pour viser 0,7 DOVDD, le rappel interne bas doit dépasser environ 5,2 kΩ hors fuites. Cette cible reste hypothétique. À 2,884 V et résistance minimale, compter 1,325 mA par ligne basse hors rappels internes. Vérifier le courant admissible du capteur en acquittement.

[100 essais complémentaires](sccbH16.csv) à 100 et 400 kHz. Figure 6-8 et tableau 6-1, fronts 10–90 % de 300 ns maximum, temps bas ≥1,3 µs et haut ≥0,6 µs. Les mesures 30–70 % du premier banc servent uniquement au diagnostic. Approximation t = 2,197 RC. À 2,2 kΩ +1 %, plafond théorique voisin de 61 pF. Capacité totale par fil incluant connecteur, sonde, nappe et entrées.

|Rappel|Plus grande capacité testée satisfaisant les critères du banc aux deux fréquences|
|---|---|
|1 kΩ|120 pF|
|1,5 kΩ|75 pF|
|2,2 kΩ|50 pF|
|3,3 kΩ|35 pF|
|4,7 kΩ|15 pF|

À 2,2 kΩ et 50 pF, montée 245 ns, temps haut 893 ns et bas 1,356 µs à 400 kHz. À 75 pF, 367 ns. Réduire la fréquence seule ne corrige pas la pente. Cibler 50 pF maximum puis mesurer. À 75 pF, essayer 1,5 kΩ si le courant admissible est prouvé. Le pilote de retour fictif vaut 30 ou 100 Ω. Le capteur relâche SDA 0,9 µs après le début du cycle pour tester un cas tardif. Le test ne certifie pas les ACK, les conditions START/STOP ou le délai réel de lecture du contrôleur. Les mesures « inf » indiquent un seuil non franchi, avec échec conservé.

## 3. Arrêt, panne et retour de courant

[64 transitions](horsH16.csv), [16 pertes ESP](retourH16.csv) et [36 impulsions](glitchH16.csv). Les instants sont accélérés pour isoler les défauts électriques. Les quatre commandes sont modélisées, les onze sorties hautes regroupées, diodes fictives de 0,3 V et résistance série. Aucun courant d’injection admissible n’est déduit de ces valeurs.

- Cas 0, 2,2 kΩ, décharge 150 Ω. Avant démarrage et à l’arrêt, RESETB ≈65 mV et PWDN ≈2,67 V. DOVDD ≈1,4 mV après 4 ms avec fuite tampon imposée de 10 µA. Avec décharge de 100 kΩ, il reste 1,15 V au même instant.
- Cas 1, quatre rappels ESP accidentels de 45 kΩ, environ 30 mV résiduels sous 150 Ω. Cas 2, contention à 3,3 V par 50 Ω, environ 2,45 V. Interdire toute transition en sortie haute active.
- Cas 3/4, perte ESP, caméra maintenue active. Avec charge résiduelle de 100 kΩ sur 44 µF après vidange forcée, retour à 2,50 V sur le rail ESP si onze sorties sont hautes contre 0,31 V avec les seules commandes après environ 3 ms. Bloquer uniquement MCLK ne garantit pas la haute impédance des données.
- Cas 5/6, arrêt anticipé, deux répétitions électriques identiques. Cas 7, RESETB flottant, il monte à 2,80 V avant autorisation. Sur une impulsion basse suivie de haute impédance, le drain de sécurité idéal maintient RESETB bas mais laisse subsister l’impulsion sur PWDN. Les défauts ne sont pas clos.

## 4. MCLK à 24 MHz

Préférer pour les essais le [74LVC1G125GW,125 Nexperia](https://assets.nexperia.com/documents/data-sheet/74LVC1G125.pdf) [C12519](https://jlcpcb.com/partdetail/C12519), 36 612 unités relevées au catalogue lors de l’étude. SOT353-1, 1 = /OE, 2 = A, 3 = GND, 4 = Y, 5 = VCC. Vérifier le symbole avant capture. Découplage local 100 nF. Alimenter en DOVDD commuté. /OE rappelé au même rail, piloté par drain ouvert indépendant. Ne pas relier directement /OE à RESETB ou PWDN. Prévoir rappel bas à l’entrée A si le GPIO11 flotte et mesurer l’arrêt au niveau bas avant la mise en haute impédance. Broche de commande /OE à allouer.

Nexperia spécifie VIH ≥2 V et VIL ≤0,8 V de 2,7 à 3,6 V, Ioff ±2 µA à VCC nul. Avec sortie ESP à haute impédance de charge et alimentation de 3,135 à 3,465 V, marges calculées de 508 et 453 mV respectivement à l’entrée A. DOVDD à 2,716 V ne laisse que 16 mV au-dessus de 2,7 V. Vérifier la tension au tampon sous appel et la traversée de la zone hors spécification. Le fichier IBIS Nexperia a renvoyé un refus d’accès. Les modèles TI ne qualifient pas cette référence.

[TI SN74LVC1G125DCKR](https://www.ti.com/lit/ds/symlink/sn74lvc1g125.pdf), [C7833](https://jlcpcb.com/partdetail/C7833), 10 138 unités relevées. Table VIH/VIL discontinue entre 2,7 et 3 V. Deux modèles PSpice exécutés tels quels, ordre des bornes différent, vérifié par script. À /OE haut et charge de 10 kΩ vers VCC, [SCEM639 v2](isoH16.csv) reste proche de 0 V, [SCEM579 v1](isoAH16.csv) suit le rappel à moins de 2 mV. Écarter la v2 pour le dimensionnement. Sa sortie active présente aussi des excursions anormales. Ce défaut de modèle ne démontre aucun défaut du silicium.

[Résultats v1](mclkAH16.csv) et [contre-essai v2](mclkH16.csv). Maxima montée ou descente 10–90 % en ns extraits par cycle sur le signal reçu, colonnes r_ns et f_ns. Les .meas tr/tf brutes peuvent associer des cycles différents en cas de rebond. Ligne idéale, entrée 3,3 V à fronts de 1 ns, VCC de 2,716 à 2,884 V.

|Vol, impédance, capacité terminale|0,1 Ω|22 Ω|33 Ω|47 Ω|68 Ω|
|---|---:|---:|---:|---:|---:|
|140 ps, 70 Ω, 10 pF|5,64|6,27|6,43|6,64|6,97|
|300 ps, 55 Ω, 15 pF|6,06|7,63|7,96|8,41|9,12|
|520 ps, 40 Ω, 25 pF|8,23|10,75|11,48|12,45|13,98|

OV3660 tableau 8-4, viser ≤5 ns, 10 ns seulement si PLL interne confirmée. Aucune valeur v1 ne garantit 5 ns sur la grille. Conserver un emplacement série près du tampon pour essayer 0 puis 22 Ω. Avec PLL et charge lourde, seul le quasi-court-circuit reste sous 10 ns dans ce modèle. Mesurer dépassement, rapport cyclique et gigue ≤1 ns à 24 MHz sur module réel. Ne pas sélectionner 47 Ω sur la seule v2.

## 5. Onze retours directs

**Marge garantie inconnue.** Les tableaux 8-3 et 5-3 du capteur ne donnent pas les garanties nécessaires à 2,8 V et le second traite du timing de trame. À 1,8 V, VOH minimal 1,62 V est insuffisant. Pour l’ESP à 3,3 V ±5 % par hypothèse, il faut VOH ≥2,599 V et VOL ≤0,784 V aux broches. À DOVDD minimal 2,716 V, il reste au mieux 117 mV de chute en haut. Une hypothèse de 95 % du rail donnerait déjà −18,6 mV. Exiger les seuils garantis sur température et charge, y compris les niveaux en sens inverse de MCLK et des quatre commandes.

[36 simulations simultanées et 1188 évaluations](dvpH16.csv). Chaque piste reprend la longueur de cuivre de P1E, 6 ps/mm supposés en plus de 21 ou 78 mm équivalents de nappe. Les profils testent 35/65/20 Ω de source, 10/25/8 pF et 55/40/70 Ω de ligne. Niveaux 100/95/90 % et bas complémentaire. Pas de diaphonie, de modèle de clamp réel, de retour commun ni de délai de via. D0–7, HREF et VSYNC basculent ensemble à cadence de stress. PCLK décalé idéalement de T/2. Les données réelles peuvent être déphasées autrement.

|PCLK|Temps disponibles avant et après le front, cas nominal pleine excursion à 3,3 V|
|---|---|
|12 MHz|40,95 / 40,67 ns|
|24 MHz|20,12 / 19,83 ns|
|48 MHz|9,70 / 9,42 ns|
|54 MHz|8,54 / 8,26 ns|

Le script encadre le front de PCLK par les seuils VIL et VIH. Il retranche 80 ps de discrétisation. Ce temps disponible doit encore couvrir le décalage d’émission, les contraintes d’entrée LCD_CAM, la gigue et les incertitudes. Colonnes vides si front ambigu ou signal PCLK lui-même, −1 pour donnée invalide. Les marges mh/ml sont échantillonnées au centre théorique à la source. À 48 MHz, le profil lourd a une marge PCLK de −244 mV à cet instant et le profil rapide présente des franchissements multiples. Les excursions simulées hors rails reflètent notamment l’absence de clamps. Vérifier à l’oscilloscope les onze broches et le taux d’erreur sur motifs connus avant d’autoriser le direct. Ne pas confondre MCLK 24 MHz et PCLK.

## 6. Reproduction et contrôle KiCad

Sur une copie intégrale de Cyclope-P1E/Dossier, KiCad 9.0.8, [ERC](erc.rpt) 10 erreurs préexistantes sur U1, huit FB/LX, GPIO1 et SW, aucune masquée. [DRC et parité](drc.rpt) zéro erreur, zéro non-connecté, zéro écart au filtre erreurs. Ces rapports concernent uniquement le témoin. Aucune nouvelle implantation. R24/R25 valent 4,7 kΩ vers VIO. Remplacement proposé par 2,2 kΩ et ajout de deux rappels de même valeur. R32/R33 sont les ponts existants. Un seul PCB, quatre couches maximum et passifs impériaux 0402 à 1206.

1. Lancer python3 pistes.py avec pcbnew puis python3 lignes.py depuis ce dossier. Contrôler les affectations et les longueurs. Sur la copie, utiliser kicad-cli sch erc --severity-error P1A.kicad_sch et kicad-cli pcb drc --schematic-parity --severity-error P1A.kicad_pcb.
2. Télécharger [scem579.zip](https://www.ti.com/lit/zip/scem579) et [scem639.zip](https://www.ti.com/lit/zip/scem639). Exécuter python3 modeles.py dossier_zip dossier_calcul. Copier les dix .cir dans le dossier de calcul. Exécuter LTspice 26.2.1 en mode -b sur chacun, rapatrier les .log en normalisant les chemins et fins de ligne. Les messages sur l’opérateur puissance de la v2 sont conservés.
3. Depuis H16, lancer python3 controle.py dossier_calcul avec NumPy. Le script utilise les RAW dvpH16, mclkH16 et mclkAH16. Les fichiers CSV sont en unités SI sauf unités explicites. 550 cas, incluant répétitions et échecs. Aucune mesure sur matériel.
