# H02 · Profil usine et bus de gestion

**Décision provisoire.** Maintenir l’AXP2101 comme premier candidat. L’option directe à 2,2 kΩ reste conditionnelle. Réserver le coût de l’adaptation au bilan tant que les niveaux et les injections dans un circuit éteint ne sont pas prouvés. Aucun schéma modifié et aucun routage engagé.

## Avant la première instruction

La [fiche X-Powers V1.4 fournie par LCSC](https://datasheet.lcsc.com/datasheet/pdf/4f32bb3c83a61e426b4e09c536b24324.pdf) correspond au fichier conservé le 30 décembre, SHA-256 `9e51d16d84d905c32a001a123be8e6c58213ee21e42d5bdb1458b731dba10f6d`. Les valeurs du document ne remplacent pas le profil programmé du lot C3036461.

|Point vérifié|Ce qui conditionne l’architecture|
|---|---|
|§6.5.3 et 0x16|Le code au reset d’alimentation 100 b sélectionne une limite de 1 500 mA. Le test de présence de source à 30 mA typiques ne négocie aucun courant. La limite ne donne pas la consommation réelle. Prévoir une limitation indépendante dès le branchement, y compris si le logiciel est absent.|
|0x18, 0x62, 0x63, 0x64|Le document indique la jauge et la charge activées, un courant de charge dépendant des fusibles, une terminaison active à 125 mA et une consigne de 4,2 V. Confirmer réglages, compatibilité avec la CTN et le pack, seuil de reprise et conditions batterie faible avant utilisation.|
|§6.5.4|VBUS, batterie, IRQ ou franchissement de 3,3 V en charge peuvent réveiller le PMIC selon personnalisation. Valider un verrou autonome à relâchement, indépendant des réveils du PMIC, qui interdit également les rails caméra. Ne pas déduire une autorisation d’un indicateur de cause de réveil.|
|0x80 et 0x90|Confirmer sur le lot les convertisseurs activés, les sorties et les tensions au reset. La [connexion P1E](../../Cyclope-P1E/Dossier/Reseaux.csv) U1.15 vers U3.1 crée une dépendance à VLOGIC. Conserver VSYS vers U3.10 et établir EN sans aucune transaction I²C.|
|Tableau 5-5|40 µA typiques sur batterie, sans VBUS, BATFET désactivé et RTCLDO seul. Soit 0,96 mAh par jour pour ce cas. Le verrou, les protections et les courants de fuite du produit restent à ajouter.|

## Liaison ESP32-S3 vers AXP

Le [contrôle KiCad](controle.py) retrouve SDA sur U1.39 et U4.24, SCK sur U1.40 et U4.25. R12 et R13 valent 2,2 kΩ vers V33. La table de brochage AXP demande 2,2 kΩ. Le tableau 5-5 donne VIH ≥ 1,3 V et VIL ≤ 0,8 V avec rappel à 1,8 V, et VOL ≤ 0,4 V à 5 mA. La limite absolue des broches ne garantit pas la compatibilité fonctionnelle à 3,3 V. À l’inverse, le [tableau des caractéristiques DC Espressif](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf) impose 0,75 × VDD pour le niveau haut. À 3,3 V cela donne 2,475 V, soit 675 mV au-dessus d’un rappel à 1,8 V. Aucun de ces branchements directs n’est qualifié aujourd’hui.

Comparer le [TCA9406](https://www.ti.com/lit/ds/symlink/tca9406.pdf) avec 1,8 V côté A et 3,3 V côté B. Garder les rappels externes de 2,2 kΩ côté A et comparer l’ajout de la même valeur côté B. Ses deux domaines doivent être disponibles indépendamment de la caméra avant la première lecture. Vérifier OE, retour de courant, ordre de mise sous tension et tenue à la coupure de chaque rail.

Les [144 essais LTspice](niveauxH02.csv) utilisent des rappels internes supposés de 8 à 12 kΩ autour de 10 kΩ, une liaison fermée de 30 Ω au niveau bas, un drain de 80 Ω d’un côté puis de l’autre, et 30 à 250 pF par côté. Au relâchement, deux réseaux RC indépendants sans accélérateur remplacent le circuit. C’est une sensibilité passive, sans garantie du comportement dynamique réel.

|Rappel externe côté ESP|Temps maximal côté ESP|Cas dépassant 300 ns sur au moins un côté|Cas dépassant 1 µs|Courant absorbé maximal par ligne|
|---|---:|---:|---:|---:|
|Aucun|2 542 ns|60/72|42/72|1,41 mA|
|2,2 kΩ|394 ns|18/72|0/72|2,85 mA|

Essayer en priorité 100 kHz si une adaptation est requise. Mesurer les deux côtés avec les équipements réels. Le courant de maintien bas ne doit pas être compté en permanence dans le budget de veille. Les [contrôles analytiques](controle.txt) recoupent les temps de montée. [ERC](interface.rpt) et [DRC](plages.rpt) rejoués sur les témoins du lot 19, respectivement schéma d’interface et empreinte isolée. Aucun de ces témoins ne valide l’intégration du bus AXP.

## Comparaison des coûts et des surfaces

[49 fiches JLCPCB](catalogue.csv) consultées le 31 décembre. Les 34 codes de départ correspondent aux MPN et portent la mention InStock. La recherche quantitative ponctuelle a retourné neuf AXP2101. Les fiches ne garantissent pas la quantité disponible en assemblage. Les fourchettes additionnent les prix extrêmes affichés, hors placement, port et frais. Les [rectangles KiCad](empreintes.csv) incluent des marges graphiques. Ils servent au tri avant placement et excluent les couloirs de routage.

|Scénario partiel|Codes et pièces|Coût indicatif USD|Encombrement et limites|
|---|---|---:|---|
|Base P1E avec AXP2101 et bus direct|34 / 84|8,72 à 13,81|U1 environ 36,6 mm². Protections et séquence à compléter.|
|Adaptation avec 1,8 V déjà disponible|35 / 89|+0,36 à 0,75|TCA9406DCTR, deux 100 nF et deux 2,2 kΩ supplémentaires, environ 27,2 mm².|
|Adaptation et 1,8 V local indépendant issu de V33|36 / 92|+0,46 à 0,95|Ajouter TLV75518PDBVR et deux 1 µF, environ 45,9 mm² au total pour cette option. Vérifier capacité effective et consommation.|
|BQ24074 et MAX17048 seuls|2 / 2 pour ces circuits|2,41 à 4,08|29,0 mm² pour les deux. Ajouter au comparatif les fonctions thermiques, les alimentations de la caméra et leurs passifs.|
|AXP192 et AXP202|Options exploratoires|Non retenu|Fiches consultées hors stock.|
|[BQ25628RYKR](https://www.ti.com/lit/ds/symlink/bq25628.pdf)|1 circuit|2,35 à 3,22|Chargeur à découpage avec chemin système. Qualification de la jauge, des alimentations et du comportement autonome à compléter séparément.|

Ces scénarios de bus ne constituent pas la BOM finale. Les [risques ouverts](AMDEC.csv) bloquent la validation. Le [relevé JLCPCB](catalogue.py) se régénère avec Python et requests en donnant un dossier de cache vide. Exécuter niveauxH02.cir en mode batch LTspice puis `python3 controle.py >controle.txt` sous Python avec pcbnew.
