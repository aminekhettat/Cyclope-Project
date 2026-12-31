# H48 · Veille profonde et alimentation hybride de l’OV3660

**Choix de banc.** ALDO1 et ALDO2 à 2,8 V, deux TPS22917DBVR avec CT de 1 nF, TLV75515PDBVR dédié au cœur et Schottky RB521S30 sur son entrée. La sortie du LDO rejoint directement le cœur. Le [schéma expérimental](protegee/Signal.pdf) expose les réseaux à raccorder. Aucune modification du routage produit. L’industrialisation reste bloquée.

[Allocations système et firmware](allocation.md) · [AMDEC](AMDEC.csv) · [Bilan LTspice](bilan.txt) · [Composants JLCPCB](catalogue.csv) · [Comparaison BOM](budget.csv) · [Reproduction](rejouer.md)

## 1. Veille sur batterie sans USB

L’utilisateur accepte le sommeil profond et un bref réveil technique. Une résistance de passage supérieure à 1 mΩ est permise si les marges électriques et thermiques restent démontrées en fonctionnement. Les anciens cas interdisant toute apparition de V33 restent utiles pour la coupure de sécurité. Ils ne définissent plus l’arrêt ordinaire.

Le [module ESP32-S3](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) indique typiquement 8 µA avec domaine RTC et mémoire RTC alimentés. Le [TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf) indique 11 µA typiques sous 3,6 V hors commutation. Le courant de 40 µA de l’[AXP2101](https://datasheet.lcsc.com/datasheet/pdf/4f32bb3c83a61e426b4e09c536b24324.pdf) correspond à BATFET désactivé et RTCLDO seul. Il ne convient pas pour prédire la veille avec SYS actif.

[144 cas LTspice](veille.csv). Bilan continu à 3,0, 3,7 et 4,2 V, rendements incrémentaux supposés 65 et 90 % hors courant propre, 5 µA de protection pack, 10 µA d’auxiliaires amont et 5 µA de fuites sous V33 en plus du module. Ces provisions ne sont ni des mesures ni des maxima. Les interfaces sont relâchées, les ALDO éteints et les diviseurs ADC sans alimentation. Le cas avec 40 kΩ supplémentaires représente R87 et R321 en série. Un seul bus I²C bloqué bas sur 2,2 kΩ ajouterait environ 1,5 mA par ligne sous 3,3 V.

|Courant AXP supposé|Total pack avec R9/R10 actuels|Avec 280 kΩ et 49,9 kΩ|
|---:|---:|---:|
|50 µA|129 à 186 µA|95 à 116 µA|
|100 µA|179 à 236 µA|145 à 166 µA|
|250 µA|329 à 386 µA|295 à 316 µA|
|500 µA|579 à 636 µA|545 à 566 µA|

Le pont passe d’environ 50 à 10 µA. Au coin étudié le plus défavorable, il reste **33,5 µA pour le PMIC** si l’on veut rester à 100 µA. L’objectif n’est donc pas démontré. Vérifier le courant batterie sur lot, à trois tensions et à froid, ambiant et chaud. Mesurer aussi la charge intégrée d’un réveil et sa fréquence. En recharge, mesurer séparément le courant VBUS et le courant signé du pack. Ne pas déduire une durée de stockage de ces seuls calculs.

La dispersion FB ±1 % retenue vient du mode PWM. Avec ±100 nA de biais et les tolérances de résistances, V33 calculé va de 3,214 à 3,398 V pour le nouveau pont. Vérifier le mode économie, l’ondulation, la tenue RF, les courants de fuite du PCB humide et la réponse à un saut de charge avant adoption. La tension simulée en veille est imposée par équation. Le macromodèle à commutation de H36 ne modélise pas correctement les courants de repos.

## 2. Marges de tension et dissipation

[840 points](rails.csv) et [546 calculs complémentaires](enveloppe.csv). Sept tensions de batterie de 3 à 4,2 V, trois résistances série de 90 à 530 mΩ, deux sollicitations globales de 0,3 et 1,2 A, erreurs opposées, deux alimentations d’ALDOIN et cinq températures de jonction de −20 à +70 °C. La stabilité d’image est annoncée de 0 à 50 °C par [OmniVision, tableaux 8-2 et 8-3](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf). La plage batterie reste exploratoire en attente du pack et des seuils de coupure.

Le 3,3 V de secours est imposé à 3,094 ou 3,465 V. Cette hypothèse ne garantit pas que le convertisseur maintienne cette tension pour toutes les combinaisons batterie et radio. Le modèle thermique ajuste le cuivre de la liaison. Les résistances des interrupteurs sont des enveloppes fixes, la dérive de l’AXP sous charge n’est pas connue. Les ±3 % de ses ALDO sont spécifiés à 10 mA. Les chutes admissibles dans le régulateur, 200 et 300 mV, sont des hypothèses de calcul. Garder l’arrêt de sécurité si SYS devient insuffisant.

|Voie|Résultat critique|Conséquence|
|---|---|---|
|ALDOIN sur SYS historique|90 sur 420 sous 2,70 V pour DOVDD, 70 sous 2,60 V pour AVDD. Dans 20 cas SYS lui-même est sous les 2,6 V requis par ALDOIN.|Ces points hors plage signalent une condition interdite. Ne pas interpréter les tensions extrapolées comme une prédiction physique.|
|ALDOIN depuis 3,3 V régulé|DOVDD ≥ 2,710 V et AVDD ≥ 2,699 V dans les 420 cas conditionnels.|Seulement 10 mV de réserve pour le tampon H16. Confirmer chez X-Powers les polarisations autorisées si ALDOIN est absent au démarrage puis supérieur à SYS. Sinon revenir aux LDO externes H15.|
|ALDO3 et interrupteur|1,4103 V au pire. 210 valeurs sous 1,425 V sur 840, dont duplication entre les deux sources.|Rejeter comme chemin de référence du cœur.|
|LDO externe 1,5 V|1,4540 à 1,5183 V avec ±1,5 % et liaison cuivre.|Réserve basse de 29 mV avant bruit et dynamique.|
|ALDO3 et interrupteur idéal de 50 mΩ|Minimum 1,4275 V.|Réserve de seulement 2,5 mV. Insuffisante pour engager la fabrication.|

À 80 mA sur le cœur, le chemin complet doit rester sous 375 mΩ si ALDO3 fournit 1,455 V. Après une liaison de 250 mΩ à 25 °C portée à 70 °C, il reste 80,8 mΩ pour l’interrupteur sans réserve. Les résistances de 175 et 265 mΩ sont les maxima à 85 °C du [TPS22917](https://www.ti.com/lit/ds/symlink/tps22917.pdf) aux points publiés 1,8 et 1,2 V. Leur emploi à 2,8 et 1,5 V est une approximation prudente à confirmer. Les pertes calculées atteignent 0,029 mW sur IO à 12,8 mA, 0,214 mW sur AVDD à 35 mA et 1,696 mW sur le chemin cœur rejeté à 80 mA. L’enjeu du cœur est la tension. Le chemin linéaire complet depuis 3,465 V vers 1,5 V dissipe environ 157 mW à 80 mA, répartis entre diode et LDO, à réinjecter dans H06.

## 3. Courants inverses

[27 cas](retour.csv). Diodes génériques et canal de 50 mΩ à 25 °C. Une Schottky série après régulation échoue sur les neuf points directs. Le cœur ne dispose que de 30 mV de chute acceptable après dispersion négative. Un MOSFET possède une diode de corps dont le sens est imposé par son montage. Dans le sens testé, il laisse jusqu’à 9,37 mA en retour à l’arrêt avec une source d’injection limitée par 220 Ω. La paire tête-bêche bloque dans les deux sens à l’arrêt, mais laisse jusqu’à 12,34 mA en sens inverse si elle reste commandée. Les fuites de ce modèle ne valent pas garantie.

Le TPS22917 est intéressant pour la rampe et la décharge QOD. Quand il est passant, le seuil de protection inverse est de l’ordre de 0,5 à 1 A. Il ne garantit pas le blocage d’un retour de quelques mA. Conserver l’isolement des signaux du capteur et tester les quatre commandes, MCLK et les onze retours avec perte de chaque alimentation. Mesurer directement le courant dans chaque ALDO avant et après désactivation.

[12 effondrements du 3,3 V](ldo.csv) avec le modèle TI du [TLV755P, section 7.1.4](https://www.ti.com/lit/ds/symlink/tlv755p.pdf). Cinq dépassent VOUT − VIN de 0,3 V, jusqu’à 1,315 V. Les maxima de courant simulés hors domaine ne sont pas des valeurs de dimensionnement. Une diode en parallèle du LDO renverrait l’énergie vers son entrée. Ici la [RB521S30](https://www.nexperia.com/product/RB521S30) est en série **avant** le LDO, anode sur V33, cathode sur C155 et VIN_D. La réserve locale se vide dans le régulateur sans alimenter volontairement V33. Cette fonction ne traite pas la remontée des deux ALDO.

[36 cas avec diode amont](amont.csv). Capacité d’entrée effective 0,47, 1 et 2,2 µF, sortie 1 µF, charges 18,75 Ω et 10 kΩ, chute en 2 ou 200 µs, retrait de EN immédiat ou retardé de 10 ou 100 µs. Aucun dépassement de 0,3 V dans cette grille. Le modèle de diode est approché et les cas ne couvrent pas les mêmes capacités que la première grille. Vérifier Vf à froid, fuite à chaud, maintien prolongé de EN, sortie prépolarisée, alimentation parasitée, court-circuit de D481 et courant d’appel de C155.

## 4. Séquence et appel de courant

[Plateau des deux options](plateau.csv), [coupure interrupteur](coupure.csv), [séquence hybride](sequence.csv) et [variations de CT](rampe.csv). Le modèle TI au nominal montre 1,439 V au minimum sur le cœur commuté avec ses charges et résistances nominales. Cette marge disparaît dans le calcul aux limites. Sur les neuf coupures séparées, la tension est inférieure à 36 mV environ 500 µs après l’ordre avec les charges résistives étudiées.

Sur les trois séquences et douze variantes, DOVDD, AVDD puis DVDD franchissent les seuils dans cet ordre. À la coupure, le cœur repasse sous 0,1 V avant AVDD puis DOVDD. Le premier modèle à impédance source nulle donne une pointe AVDD de 316 mA, supérieure au calibre nominal de 300 mA de l’ALDO. Avec 80 mΩ de source, passer de 470 pF à 1 nF abaisse la pointe de 215 à 147 mA. Avec 250 mΩ, de 124 à 95 mA. Ces essais utilisent des charges résistives et une source imposée. L’impédance et la boucle de l’AXP restent à mesurer. La colonne energie intègre le courant, donc exprime une charge en coulombs. Ne pas déduire le temps d'attente logiciel de ces modèles, dont les écarts sont documentés dans H14.

## 5. KiCad et nomenclature

|Bloc isolé|Broches vérifiées|Liaisons encore ouvertes|Prix indicatif USD|
|---|---:|---:|---:|
|[Trois interrupteurs](alimentation_axp/Signal.pdf)|58|31|0,55 à 1,18|
|[Hybride sans diode](hybride/Signal.pdf)|53|29|0,55 à 1,10|
|[Hybride avec diode](protegee/Signal.pdf)|55|30|0,63 à 1,27|

ERC zéro après ajout du repère de puissance de VIN_D. Le [premier rapport](avant_diode.rpt) est conservé. Le générateur vérifie la continuité logique V33, D481, C155 et U153. DRC géométriques 0,15 et 0,20 mm et parité sans erreur sur trois projections temporaires quatre couches. Le code 5 est attendu pour les liaisons ouvertes. Passifs 0402. Ni implantation complète ni simulation physique de la nappe. Aucune carte auxiliaire.

[Budget](budget.csv) à périmètre H37. Le choix avec diode et CT de 1 nF donne 121 pièces et 54 codes si le verrou T3 est conservé. En retirant provisoirement les 18 positions listées dans budget.py, il reste 103 pièces et 45 codes. Ce chiffre exclut les ajouts pour l’arrêt de secours, les mesures ADC et le remaniement de la commande caméra. Les connexions de U301 et U321 devront être revues si INT_N disparaît. Ne pas utiliser cette projection pour commander. La disponibilité JLC est un instantané.
