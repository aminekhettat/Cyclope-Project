# H14 · Autoriser ou bloquer la caméra

**Décision provisoire.** Garder la DCM3M120M7 comme cible. Interdire l’activation sur seule lecture de l’ADC. Tester en priorité une surveillance indépendante du cœur, une coupure sur défaut mémorisé et des LDO externes commandables. Aucun schéma figé. Une carte, quatre couches maximum, passifs impériaux 0402 à 1206. Les acquisitions ci-dessous sont numériques.

[Chronogrammes](chronos.svg) · [Bilan](bilan.txt) · [AMDEC et allocations](AMDEC.csv) · [Interface H04](../04-camera/README.md)

## 1 · Témoin GEN2 modernisé

Le schéma Eagle MAKKI_ISMAIL_ESPS3_CAM et PCB_SCH.pdf confirment la voie MCP73831. R4 de 5,1 kΩ donne environ 196 mA, soit au moins 6,1 à 8,2 h pour 1200 à 1600 mAh à courant constant depuis zéro, avant fin de charge à tension constante. À 5 V et cellule à 3,7 V, le chargeur dissipe environ 255 mW. Q3 DMG3415U relie VBAT à VHI hors USB, grille sur VBUS. D4 MBR540 alimente VHI depuis USB. À 0,5 A, hypothèses de 0,4 V contre 50 mΩ pour une diode idéale active, pertes de 200 contre 12,5 mW. Mesurer aussi la transition et le retour batterie sous USB faible.

Remplacer U2 par TPS63802 sur VHI, verrou TPS3424 sur EN. Le chemin USB doit rester indépendant de cet EN. Les 196 mA s’ajoutent au courant système. Prévoir limitation globale selon source, CTN et inhibiteur matériel, protection pack et sous-tension, jauge, blocage inverse et essais de terminaison sous charge. Aucun avantage de BOM établi face aux [variantes intégrées](../05-comparaison/README.md). [Chargeur Microchip](https://www.microchip.com/en-us/product/mcp73831).

**Ne jamais brancher la nouvelle nappe sur J1.** Eagle donne 10 à la masse, 11 à 3,3 V et 23/24 sur D1/D0. Q1 et la régulation 2,8 V historiques ne réalisent pas les trois commutations. Référence du capteur historique non confirmée.

## 2 · Nappes et énergie

Plans fournis ia3.pdf v0.9 et ia.pdf v1.3, page 3. Contacts 4/10/11 à 2,8/1,5/2,8 V. Sur la 3 MP, 1/23/24 sont NC. Sur la 5 MP, 1 est STROBE et 23/24 deviennent alimentation AF 2,8 V et masse AF en option. Ne pas monter l’AF. Vérifier également l’affectation des données. Les dessins indiquent environ 21 et 78 mm en longueur respectivement. Exiger le plan coté de la variante livrée avec objectif, nappe, face cuivre et repère 1. Contrôler le décalage de 2,50 mm relevé en H04 sur la CAO avant décision. Pas de deuxième carte.

|Module|USD indicatifs hors options à 1 / 10 / 50 / 200 / 1000|A / cœur / IO en mA|Puissance aux broches|
|---|---|---|---|
|OV3660|10 / 8 / 7 / 6 / 5|28 / 64 / 6|191,2 mW|
|OV5640|20 / 16 / 14 / 12 / 10|30 / 98 / 9|256,2 mW|

Prix du dossier propriétaire, disponibilité JLCPCB non confirmée. Courants JPEG pleine définition, usages différents. Comparer à 640 × 640 après recadrage ESP, 5 puis 10 images/s, même scène, radio et durée. Ni autonomie ni coût assemblé déduits de ces chiffres. Les plans FD5640 fournis dcx/fd indiquent DOVDD jusqu’à 2,8 V. Sur ada.sch et ada.brd, X1.11 rejoint 3,3 V. Ce montage dépasse les 3 V de service publiés pour les capteurs. Les limites absolues ne qualifient aucun mode. Écarter la carte SPI additionnelle.

## 3 · Interrupteurs ou LDO

Trois sorties ALDO simulées par sources, indépendantes du démarrage ESP. Maintenir les commandes basses par matériel. Contrôler l’AXP et ses registres avant autorisation. Les ±3 % sont une hypothèse sous charge, la valeur à 10 mA ne garantit pas les appels simulés.

- [PMOS](commandeH14.csv) avec rappel source et commande à drain ouvert simulée. À 1,455 V, 10 kΩ et 1 nF, VGS vaut −1,441 V. Exiger une résistance garantie à ce niveau ou plus bas. Les 150 mΩ et le plafond 5 A sont imposés. À 12 ms il reste 1,445 V sans décharge et le défaut d’injection donne 11,4 mA inverses. Ajouter décharge, limitation de pente et isolation. Aucun MOSFET qualifié ici.
- [TPS22917DBVR](https://www.ti.com/lit/ds/symlink/tps22917.pdf) candidat C2681320 à reconfirmer. VIN 1, GND 2, ON 3 avec rappel bas, CT 4 vers VIN, QOD 5 relié à VOUT 6. Exiger ON ≤0,35 V au repos et ≥1 V en marche. Ne pas compter sur la protection inverse pour bloquer des µA injectés par les signaux.
- [LDO depuis 3,3 V](externeH14.csv), 48 points, bus 2,9 à 3,465 V, erreur ±2 %, chute minimale supposée 250 mV, résistance 100 mΩ, plus 250 mΩ sur les sorties 2,8 V. Partage du 2,8 V ou deux sources. Minimum cœur 1,462 V en 3 MP et 1,458 V en 5 MP. Pertes instantanées maximales calculées de 191 et 282 mW. Étudier l’impact cellule et peau. Le calcul statique sous échelon ignore boucle réelle, filtrage, stabilité capacitive, bruit, courant de repos et séquence des EN. Garder les deux coupures distinctes si 2,8 V partagé. Cœur interne à 1,8 V d’interface soumis à accord fabricant.

## 4 · ADC avant chaque interrupteur

[180 cas](adcH14.csv). Pont 15 kΩ / 10 kΩ, 6 kΩ équivalents, 100 nF portés à 120 nF, constante 720 µs. Les trois ponts permanents consommeraient ensemble 284 µA à tensions nominales. Échantillonneur fictif 20 pF via 1 kΩ pendant 2 µs. Fuites ±1 µA. ADC1 ATTEN2 étalonné, plage 0–1,6 V, budget supposé ±10 mV. Voir les [recommandations Espressif](https://documentation.espressif.com/esp-hardware-design-guidelines/en/latest/esp32s3/esp-hardware-design-guidelines-en-master-esp32s3.pdf). Colonnes gain_min/max avec stress supplémentaire ±0,5 %.

Quatre acquisitions de 5 à 6,5 ms, dispersion ≤1,43 mV à l’entrée. À 1 %, 1,4 V réels peuvent donner 1,457 V estimés et 1,5 V donner 1,440 V. Même stables, les lectures se chevauchent. À 0,1 %, l’erreur reste trop élevée pour protéger les marges aval. Exemple prudent avec une erreur bornée à 45 mV et 27,6 mV de chute, il faudrait mesurer entre 1,498 et 1,530 V. La borne d’erreur reste à qualifier. Exiger quatre mesures dans la fenêtre avec dispersion ≤5 mV, délai maximal proposé 10 ms après stabilisation amont. Interdire tout nouvel essai automatique sur défaut, incohérence I²C ou délai dépassé.

[18 cas OFF](isoH14.csv). Trois diodes fictives 0,3 V + 50 Ω vers ESP éteint. À 3,5 V usine sur trois voies, 1,068 V résiduel pour 66,57 kΩ et 1,098 V pour 1 MΩ après 3 s. Avec isolation idéale 1 GΩ et rappel 100 kΩ uniquement hors tension, le modèle reste à zéro. Exiger isolation hors alimentation spécifiée et test de fuite à chaud.

ADC1 saturé sur P1E. GPIO1/2 touches, GPIO3 strap, GPIO4–7 D0–3, GPIO8–10 PCLK/HREF/VSYNC. Sur le firmware historique 756007d, GPIO1/2 servent aux synchros, 4–9 à la caméra et seul 10 paraît libre hors strap. Vérifier le [module](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf). Étudier un multiplexeur isolant avec référence de contrôle et une fenêtre matérielle indépendante. Aucun déplacement de GPIO validé.

## 5 · Séquence et niveaux

[3 MP](sequenceH14.csv) et [5 MP](cinqH14.csv), chacune sur 8 scénarios × 3 coins corrélés. Même commande pour comparer les charges. Vérifier séparément la procédure du 5 MP avant substitution. [OV3660 §2.4.2 fig. 2-6](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf). EN à 8/13/18 ms. Dernière entrée à ±2 % de l’amont avant 28 ms, dans les limites de fonctionnement. Seuil projet DOVDD 2,6 V pour la variante 2,8 V. Puis surveillance des fenêtres jusqu’au reset. Dans le coin lent, stabilités à 11,463 / 16,464 / 21,465 ms. PWDN haut puis bas à 28 ms, soit 6,535 ms après le cœur pour 5 ms requis. XVCLK autorisé à 29 ms, RESETB libéré à 30 ms, SCCB à 51 ms. Marges de 1 ms sur la règle des 20 ms après reset et de 20 ms sur les 2 ms d’horloge. Les commandes sont normalisées. Les fronts physiques restent à vérifier.

|Cas|Critère et résultat|
|---|---|
|0|À −3 %, 10 µF, rampe 2 ms, chemin cœur 265 + 80 mΩ et surcharge +25 %, minimum 1,4274 V en 3 MP contre 1,4127 V en 5 MP pour 1,425 V requis. Marge 3 MP insuffisante pour absorber des incertitudes supplémentaires.|
|1–3|eFuse cœur 3,5 V, firmware vierge ou perte I²C. EN inhibés par hypothèse, sorties sous 0,1 V. Tester la logique réelle.|
|4|Effondrement imposé à 48 ms avant reset. Échec sur les trois rails. Détecter la perte assez tôt et garantir une réserve d’énergie.|
|5|Arrêt anticipé à 49 ms. La requête tardive injectée à 51 ms doit être annulée.|
|6|Creux imposé de 200 mV dans la cible des interrupteurs, charge accrue. Le cœur sort de sa plage aux trois coins.|
|7|ADC bloqué valide, cœur à 1,4 V. Démarrage indu dans les trois coins. Ajouter inhibition matérielle indépendante.|

Arrêt nominal, horloge coupée et reset imposé environ 150 et 100 µs avant désactivation cœur à 52 ms. AVDD puis IO à 59 et 66 ms. Sous 0,1 V à 55,996 / 63,932 / 70,932 ms au coin lent avec décharge 150 Ω. Les délais de montée 0,3 à 2 ms et de propagation 0,25 à 1,5 ms sont exploratoires. Le modèle autorise le courant inverse en conduction et limite à ±300 mA. Ni absence de retour ni stabilité de boucle démontrées.

[Clamp](clampH14.csv) à 20 MHz et 25 pF. Avec 100 Ω et caméra éteinte, injection moyenne simulée 14,3 mA. Avec 1 kΩ en marche, niveaux à mi-bit de 1,78 et 1,52 V. Rejeter le clamp seul. Exiger OE inactif au reset, isolation des onze retours DVP et adaptation XCLK/RESET/PWDN. SCCB indépendant de l’I²C AXP, rappels à DOVDD et isolation bidirectionnelle. À 1,8 V, VOH minimal 1,62 V contre VIH ESP 2,475 V. À 2,8 V, obtenir VOH/VOL et VIH/VIL garantis puis mesurer fronts, retard et décalage données/PCLK sur nappe réelle. Voir H04.

## 6 · Reproduction et limites

384 cas LTspice 26.2.1, dont 38 avec le [modèle TI SLVMCE9](https://www.ti.com/lit/zip/SLVMCE9) PSpice Final 1.00 du 14 décembre 2017. Convertir localement avec `python3 modele.py package.zip switch14.lib`. Le script vérifie le SHA-256, retire une parenthèse et une définition redondante. Ordre du modèle CT GND ON QOD VIN VOUT. Avertissement de diode DD avec N = 0,01 conservé. Vérifier les logs avant utilisation.

Banc unitaire 100 Ω / 1 µF, sensibilité reference 10 Ω / 200 nF, puis [comparaison TI](datasheetH14.csv) 10 Ω / 1 µF. CT ouvert représenté par 1 fF. À 5 V, 539 µs simulées contre 55 µs typiques entre 10 et 90 % de VIN. Rapport modèle/typique de 0,21 à 9,79 sur la grille. Ne pas dimensionner les temporisations sur ce modèle converti.

Copier les dix .cir et la bibliothèque dans un dossier de calcul. Exécuter LTspice en mode -b sur chaque .cir. Rapatrier les .log en normalisant les chemins et fins de ligne. Depuis H14, avec Python 3 et NumPy, lancer `python3 -B controle.py chemin/sequenceH14.raw chemin/cinqH14.raw > bilan.txt`. Conserver le lecteur relatif P1G/05-verrou. Les CSV trace0/4/6/7 donnent des échantillons espacés d’environ 50 µs, temps en ms, tensions en V, courants Va/Vd/Vio en mA. gate représente l’autorisation interne abstraite. Les critères utilisent les pas bruts. Les autres CSV utilisent les unités SI sauf indication explicite.

À faire sur références physiques et modèles qualifiés : stabilité LDO et charge capacitive, grilles réelles, reset et rebonds, firmware figé en marche, croisement batterie/USB, températures extrêmes, charge seule sans réveil, séquence avec isolation et charge Wi-Fi mesurée. Sonder de part et d’autre de chaque coupure, sur le connecteur et à la caméra. Aucun nouveau contrôle ERC, DRC ou parité sur ces bancs sans schéma ni PCB. Aucune mesure sur prototype.
