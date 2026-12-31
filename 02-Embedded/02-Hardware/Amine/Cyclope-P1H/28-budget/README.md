# H28 · Rappels caméra et budget GPIO de la monocarte

**Proposition d’essai** — garder quatre résistances discrètes pour la mise au point de [H16](../16-dvp/README.md), puis essayer RN281 seul si la nappe et le module acceptent la même valeur sur les quatre lignes. Écarter RN282. Le gain de surface reste faible. Aucun routage produit engagé.

[Affectation U4](GPIO.csv) · [Schéma mixte](mixte/Budget.pdf) · [Résultats LTspice](bilan.txt) · [AMDEC](AMDEC.csv) · [BOM](nomenclature.csv) · [Achats théoriques](quantites.csv) · [Écarts par rapport à P1E](ecarts.csv)

## Comptage des composants codés

|Projet|Codes|Pièces|Somme des rectangles en mm²|Coût indicatif USD|
|---|---:|---:|---:|---:|
|P1E témoin|34|84|1 048|8,72–13,81|
|AXP2101, discrets|49|113|1 205|11,40–18,02|
|AXP2101, RN281|50|110|1 204|11,40–18,03|
|BQ25628 et MAX17048, RN281|53|110|1 183|14,20–22,05|
|AXP2101, deux réseaux|51|107|1 202|11,41–18,06|

[Calcul complet](synthese.csv) à périmètre d’achat [H19](../19-monocarte/README.md), hors 21 points cuivre, pack, faisceau, module, mécanique et pose. Les extrêmes de prix ne correspondent pas forcément au même volume. Les rectangles sur deux faces excluent le routage, la réserve RF et les contraintes de hauteur. Leurs sommes ne démontrent aucun ajustement dans 42 × 19 mm.

- Partir de 116 poses Ac ou B, avec trois LDO indépendants. Intégrer [H27](../27-logique/README.md), dont R11 et la suppression de R86. Il reste 115 poses.
- Réutiliser R151 à R153 des LDO pour maintenir les trois GPIO à zéro. Retirer les trois doublons R29 à R31 et ajouter Q281 pour isoler STOP, soit 113 poses. P1E conserve ses protections dans le décompte des deux projections, sous réserve des changements déjà décrits en H19.
- RN281 remplace R24, R162, R25 et R161. Gain de 1,33 mm² et trois poses pour un code de plus. Aucun gain de courant attendu à résistance identique. Un fil maintenu bas sous 2,8 V consomme environ 1,27 mA et dissipe 3,56 mW dans son rappel. Compter notamment PWDN en acquisition. À l’arrêt, ce calcul suppose DOVDD déchargé et aucune injection.
- La projection AXP mixte dépasse encore P1E de 26 poses et 16 codes. Il manque la solution aux retours DVP, l’inhibition indépendante en défaut précoce, la preuve des profils de charge et du courant USB, la protection thermique complète et le retour non visuel hors téléphone. La BOM et les deux heures d’autonomie restent ouvertes.

## Essais électriques

218 cas LTspice avec modèles comportementaux. Les capacités mutuelles sont des hypothèses de sensibilité. Aucune extraction électromagnétique ni mesure de composant.

**[RN281](reseau.csv), 80 cas.** Quatre éléments indépendants, 2,2 kΩ ±1 % au DOVDD commuté seul. À 2,716 V et 400 kHz, résistance majorée de 1 ou 3 %, acquittement fictif de 30 ou 100 Ω, couplages de 0,001 à 2 pF. La montée 10–90 % maximale atteint 272,37 ns à 50 pF, 322,32 ns à 60 pF et 397,24 ns à 75 pF. Cible 300 ns. PWDN reste sous 66 mV pendant cet essai. RESETB atteint 2,813 V au pire, soit 97 mV au-dessus du rail. Vérifier les limites sur le module. Conserver les essais séparés de démarrage, d’arrêt, de rappels internes et de panne H16. Le banc RN281 seul couvre la communication en régime établi.

**[RN282](couplage.csv), 90 cas.** Regrouper le rappel bas MCLK et les trois EN expose EN_IO à chaque front. Pour 5 à 25 pF par entrée et 0,001 à 2 pF entre voisins, le pic atteint 0,803 V en haute impédance. Trois cas sur quinze à 24 MHz dépassent le bas garanti de 0,3 V du [TLV755P](https://www.ti.com/lit/ds/symlink/tlv755p.pdf). Le pic ne prouve pas une activation. Avec rappel ouvert, maximum 1,433 V. Avec pont de 1 Ω, 3,444 V. Avec commande basse de 50 Ω sans pont, maximum 0,256 V. Conserver des résistances séparées, éloigner MCLK des EN et mesurer au démarrage avant exécution du logiciel.

**[Q281](arret.csv), 48 cas.** BSS806N approché par un MOS niveau 1, SYS de 3,16 à 4,8 V, rappel MR de 10 ou 30 kΩ. Après démarrage, une impulsion haute de 100 µs sur GPIO45 donne au moins 100,84 µs sous 0,25 SYS dans les deux scénarios nominaux. Une commande de 2 µs donne moins de 3 µs, insuffisant pour les 10 µs attendues. Pont de 100 kΩ vers SYS ou injection de 50 µA peuvent provoquer un arrêt parasite. Ne pas homologuer ce montage sans contrôler les fuites, la tenue ESD et le recouvrement entre STOP et reset. Le banc impose la tension de grille pendant la commande et ne reproduit pas l’effondrement en boucle fermée du 3,3 V.

## Affectation proposée et conditions

D’après le [module N16R8, tableau 3-1](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) et le [circuit ESP32-S3](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf). Les GPIO35 à 37 sont réservés à la PSRAM. Aucun groupe de trois ADC1 libres. L’option de mesure amont de H14 nécessiterait une autre allocation.

GPIO38 commande /OE en drain ouvert, avec R163 vers DOVDD. R164 tient GPIO11 bas et R32 reste disponible en sortie du tampon. GPIO39, 41 et 42 commandent DOVDD, AVDD puis DVDD. Les précharger bas avant activation. GPIO40 passe à la LED, avec risque de flash à vérifier. PG rejoint le verrou H27. Réserver le débogage à USB Serial/JTAG et vérifier le comportement ROM, les straps et les eFuses avant toute activation de ces GPIO JTAG. GPIO45 doit rester bas au démarrage pour VDD_SPI. Aucune écriture d’eFuse prévue.

GPIO44 reçoit INT_N sur TP1. Ne pas brancher de sortie UART sur ce point. GPIO43 reste TXD0 sur TP2. Tester programmation USB sur carte vierge, redémarrage durant STOP et perte de V33 avec caméra alimentée avant validation.

## Empreintes et vérification

Réseau [YC124](https://datasheet.lcsc.com/datasheet/pdf/63385612cd4755da2330a030269c8f6e.pdf), quatre éléments 0402 indépendants entre 1–8, 2–7, 3–6 et 4–5. [Guide Yageo figure 5 tableau 3](https://yageogroup.com/content/Resource%20Library/Product%20Guide-Catalog/yageo_PYu-R_Mount_10_19050818_343.pdf), pas 0,50 mm, plages 0,50 × 0,30 mm et largeur externe 1,80 mm. [C728724](https://jlcpcb.com/partdetail/C728724) et [C136853](https://jlcpcb.com/partdetail/C136853) au catalogue lors du relevé. Équivalents UNI-ROYAL C414595 et C414600 à requalifier sur empreinte. Modèle 3D et capabilité PCBA de ce réseau à confirmer.

Exécuter les trois .cir avec LTspice 26.2.1 en mode -b, puis python3 controle.py, python3 kicad.py avec KiCad 9 et pcbnew, enfin python3 budget.py. Les dossiers discrets, mixte et double sont des essais indépendants du même sous-ensemble sur quatre couches. J0 représente les nœuds externes. Le premier ERC a signalé MR_N déclaré en entrée sans pilote actif. Le point de connexion à U81.3 est passif dans cette projection, avec le rappel interne testé dans arretH28. Aucun filtre de violation ajouté.

Sur chacune des trois projections, ERC zéro, géométrie DRC zéro y compris à 0,20 mm et parité zéro. **Neuf connexions en attente par essai** car aucune piste n’a été tracée. Ces résultats ne valent pas vérification de la carte entière.
