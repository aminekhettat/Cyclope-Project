# H95 · Onze retours vidéo et une horloge en trois boîtiers

**Décision avant routage.** Garder la porte active H60 pour la maquette de référence. Si les onze lignes exigent une adaptation, comparer en premier trois TXU0104 RUT avec cette porte. La variante mixte réduit la surface de 9,58 mm² et économise une pose, mais XCLK met plus longtemps à revenir au repos et le prix augmente. Aucune variante n’est qualifiée pour fabrication.

[Schéma de banc](DVP.pdf) · [Exigences](exigences.md) · [AMDEC](AMDEC.csv) · [Nomenclature](nomenclature.csv) · [Résultats](verification.txt)

## 1. Affectation au banc

|Composant|Vers le WROOM|Vers la caméra|
|---|---|---|
|U95, TXU0104RUTR|D0 à D3|Aucune voie|
|U96, TXU0104RUTR|D4 à D7|Aucune voie|
|U97, TXU0304RUTR|HREF, VSYNC et PCLK|GPIO11 vers MCLK à J2.13|

VCCA sur DOVDD commuté à 2,8 V, VCCB sur 3,3 V et deux 100 nF par circuit. RUN commande les trois OE actifs hauts avec rappel commun de 10 kΩ à la masse. Sur U97, B4 est une entrée en broche 7 et A4Y une sortie en 5. R95 tire cette sortie vers zéro avant R32 de 22 Ω. J0 représente les interfaces internes, sans connecteur ajouté. Les quatre commandes H93 restent en drain ouvert.

Les [36 broches contrôlées](broches.csv) suivent les tables 4-1 du [TXU0104](https://www.ti.com/lit/ds/symlink/txu0104.pdf) et 6-1 du [TXU0304](https://www.ti.com/lit/ds/symlink/txu0304.pdf). Le modèle IBIS RUT de H65 présente six écarts de brochage. Les essais suivants utilisent des équivalents de sensibilité. Aucun modèle IBIS RUT corrigé et qualifié n’est disponible dans ce banc.

## 2. Extinction et perte de tension

[LTspice 26.2.1](horlogeH95.cir) · [Journal](horlogeH95.log) · [15 cas](arret.csv). Comparaison à 2,8 V, source hypothétique de 50 Ω, fuite adverse de 5 µA et charge concentrée de 30 pF. La commande libère la sortie pendant un niveau haut. Le temps est compté depuis la libération effective, hors délai interne OE. Le repère 0,54 V vient du [tableau 8-4 OV3660](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf) à 1,8 V. Son emploi à 2,8 V sert à comparer les descentes sans établir le seuil réel.

|Rappel|Tension à 100 ns|Temps estimé vers 0,54 V|Courant moyen du rappel à 50 %|
|---|---:|---:|---:|
|Sortie active basse|0,00036 V|3,56 ns|0|
|1 kΩ|0,107 V|49,2 ns|1,33 mA|
|4,7 kΩ|1,380 V|237 ns|0,295 mA|
|10 kΩ|2,012 V|517 ns|0,139 mA|

Même à 1 kΩ, la descente simulée dépasse une période de 24 MHz. Un défaut asynchrone peut donc produire un dernier front tardif. Sans rappel, le modèle à 100 MΩ ne couvre ni écrêtage ni protections internes et ne permet pas de garantir un zéro. En arrêt normal, imposer RESETB bas puis arrêter GPIO11 bas et vérifier XCLK avant de retirer RUN. Au démarrage, maintenir GPIO11 bas pendant l’autorisation. Qualifier la largeur des premières et dernières impulsions, le courant sous charge et le rapport cyclique en régime établi. Le changement de logique ne doit pas neutraliser la surveillance de H60.

[Essai hors tension](retourH95.cir) · [Journal](retourH95.log) · [Résultats](fuites.csv). Les deux références spécifient une sortie haute impédance si un rail est sous 100 mV ou déconnecté et que l’autre reste valide. La somme pessimiste de douze fuites de 2,5 µA donne 30 µA. Le courant de broche n’est pas assimilable à un courant d’alimentation garanti. Le banc force cette somme au rail absent pour borner la sensibilité de la décharge. Avec 1 µF et 4,7 kΩ, 100 mV sont atteints en 5,81 ms. Avec 16 µF, en 92,89 ms. Au-delà de 100 mV, le modèle ne prédit plus l’état des sorties. Les résistances balayées ne sont pas ajoutées au produit. Vérifier également les quatre chemins H93 et les LDO, la perte de masse et la reprise de DOVDD avec RUN haut.

## 3. Niveaux, temps et consommation

Sur les 96 cas de nappe H65 sans contact dégradé et une excursion supposée de 10 à 90 %, les repères de Schmitt 1,92 et 0,56 V laissent 508 et 243 mV au minimum à l’entrée. Ces seuils proviennent de points de caractérisation distincts. Obtenir les garanties à la tension réelle sous charge. Aux sorties à 100 µA, les bornes VCCB − 0,1 V et 0,1 V donnent 650 mV de réserve statique avec V33 commun de 3 V, sans bruit. Cette garantie ne couvre pas XCLK chargé par 1 kΩ.

[216 budgets](temps.csv). Les tableaux de commutation à VCCA de 2,3 à 2,7 V et VCCB de 3 à 3,6 V indiquent 0,5 à 12 ns de A vers B. **La consigne de 2,8 V sort de cette plage de caractérisation.** Utiliser les 11,5 ns de dispersion pour la sensibilité uniquement. Enlever à la demi-période les franchissements des onze lignes de H65, les 11,5 ns, la garde numérique et les 3,7252 ns du modèle de sortie avec réseau à 47 Ω. Le réseau est un cas de stress séparé du devis. Les charges et les parasites du PW de H65 ne garantissent pas le RUT.

|PCLK|Cas à fenêtre positive sur 54|Reste minimal sur les fronts exploitables|
|---|---:|---:|
|10 MHz|48|29,18 ns|
|12 MHz|48|20,85 ns|
|24 MHz|48|0,016 ns|
|40 MHz|0|−8,32 ns|

Six cas présentent des franchissements invalides à chaque cadence. La fenêtre précède les déductions pour décalage d’émission réel, gigue et acquisition du S3. Commencer les mesures à PCLK 10 MHz avec le témoin XCLK 20 MHz de H92. Ne pas confondre la fréquence retournée et la fréquence XCLK fournie au capteur.

[Consommation calculée](puissance.csv). Utiliser I = C × V × f par voie, avec les Cpd typiques de 2 pF en entrée et 13 pF en sortie, extrapolés des tables TI à 10 MHz. Ajouter 10 pF par sortie vidéo et 8 à 30 pF sur MCLK. Pour PCLK 10 MHz, XCLK 24 MHz et 15 pF, estimer 18,84 à 25,49 mW en comptant le rappel et 0,25 à 0,5 cycle par période sur les dix voies hors PCLK. Il s’agit du bloc et de ses charges, sans soustraire la consommation du circuit remplacé. Relever les courants de chaque alimentation avant de réviser l’autonomie.

## 4. Comparaison à périmètre commun

[Budget](budget.csv) sur la projection H60, R32 fixé à 22 Ω pour tous. Les lignes incluent les circuits de conversion, découplages et rappels retenus. Les variantes isolées conservent chacune un rappel RUN. Aucune résistance de série n’est ajoutée aux onze sorties vidéo. Comparer les coûts hors assemblage à quantités identiques avant commande.

|Configuration|Poses bloc|Somme des rectangles KiCad|USD bloc|Poses / codes carte|
|---|---:|---:|---:|---:|
|Direct avec porte active|3|13,36 mm²|0,018–0,037|114 / 47|
|Trois TXU0104 avec porte active|13|50,38 mm²|0,950–1,913|124 / 48|
|Deux TXU0104 et un TXU0304|12|40,80 mm²|1,377–2,496|123 / 48|

Le [relevé JLCPCB](catalogue.csv) indique le [TXU0104 C5187176](https://jlcpcb.com/partdetail/C5187176) et le [TXU0304 C2959768](https://jlcpcb.com/partdetail/C2959768) disponibles à la consultation. La projection H60 est historique. Ce chiffrage ne constitue ni une BOM finale ni un accord pour agrandir la carte. La [boîte englobante](occupation.csv) du placement de test mesure 127,97 mm². Les rectangles de composants excluent le routage, la sérigraphie et les dégagements de fabrication supplémentaires.

## 5. Contrôles de reproduction

Générer les deux circuits avec horloge.py et retour.py, exécuter LTspice et conserver les journaux. Lancer python3 -B kicad.py avec KiCad 9 et pcbnew, puis python3 -B controle.py et python3 -B budget.py. Le générateur utilise H29 en lecture seule et place le banc sur une copie temporaire à quatre couches. Le [projet d’étude](KiCad/DVP.kicad_pro) contient le schéma, sans PCB de fabrication.

[ERC](erc.rpt) sans message. [DRC à 0,15 mm](drc.rpt) et [DRC à 0,20 mm](drc-020.rpt) sans violation géométrique ni erreur de parité. Les 25 connexions ouvertes entraînent le code de sortie 5 attendu. Ne pas libérer ce banc pour fabrication. Vérifier encore les règles d’assemblage du RUT à pas de 0,4 mm et les remontées de soudure, la tenue ESD, les niveaux et les timings sur module réel.
