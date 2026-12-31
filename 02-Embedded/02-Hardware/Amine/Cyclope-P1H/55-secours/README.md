# H55 · Obtenir une remise à zéro même si V33 reste chargé

**Résultat complémentaire H50.** [Les huit essais du modèle TI](../50-boutons/convertisseur.csv) montrent un démarrage dans les quatre cas prolongés. PG reste haut à la fin de ces traces malgré la chute de EN. L’hypothèse de PG indisponible doit donc être traitée avant toute validation.

**Résultat.** Une coupure de la commande EN ne suffit pas à démontrer la remise à zéro du S3. Tester le chemin PWROK de l’AXP vers EN du TPS63802, puis PG vers l’entrée MR du MAX811T alimenté en V33, enfin la sortie du superviseur vers CHIP_PU. Pas de verrou dédié. La reprise de l’alimentation peut libérer le reset matériel. Le programme doit revenir à la veille silencieuse et demander un nouveau geste validé. Ce chemin ne garantit ni la coupure de SYS ni l’absence d’une boucle si le profil PMIC relance sur appui bloqué.

## Pourquoi reprendre H22

Dans [H22](../22-reset/README.md), un retour de tension réarmait le superviseur sans geste. La spécification actuelle admet ce réveil technique sous réserve d’une inhibition matérielle de la caméra avant le premier code et d’aucune activation fonctionnelle. Le MAX811T émet un reset, il ne mémorise pas une demande d’arrêt. Un firmware figé doit être remis à zéro sans appel au logiciel ou au téléphone.

La table 9-1 du [TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf) donne PG bas quand EN est bas et VIN reste au-dessus du seuil UVLO descendant. En sous-tension profonde l’état peut être indéfini. Le [MAX811T](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX811-MAX812.pdf) demande une impulsion MR de 10 µs, bas à 25 % de VCC maximum et haut à partir de 70 % quand VCC dépasse le seuil maximal de surveillance. Son rappel de 10 à 30 kΩ limite le courant statique additionnel à moins de 0,36 mA à 3,6 V avec MR bas. Le maintien après relâchement est de 140 à 560 ms. La spécification de PG à 1 mA doit aussi être vérifiée en transitoire, avec la sonde et les capacités réelles.

## Résultats

[96 essais LTspice](coupure.csv). Le modèle isole la décharge du rail de celle des circuits d’observation. Source idéale déconnectée pendant 40 ou 100 µs, 1 ou 10 ms. Tension initiale de 3,215 ou 3,365 V, capacité effective de 10 ou 22 µF, charge de 1 ou 100 kΩ et pont FB de 329,9 kΩ. Trois hypothèses PG, immédiat, retard de 14 µs ou indisponible. Les 14 µs de la fiche concernent la baisse de FB. Leur utilisation ici explore un délai, sans garantir le délai EN vers PG. La modélisation de MR emploie une source de 0,4 V derrière 1 Ω, une capacité de 400 pF et un rappel de 10 kΩ. Le réseau témoin de CHIP_PU comporte 10 kΩ et 1 µF.

|Coupure|Minimum V33|Minimum du réseau RC|Cas où V33 reste au-dessus de 3,15 V sur 8|Cas avec MR bas pendant au moins 10 µs parmi ceux-ci, hypothèse retardée|
|---|---:|---:|---:|---:|
|40 µs|3,202 V|3,215 V|8|8|
|100 µs|3,183 V|3,215 V|8|8|
|1 ms|2,908 V|3,200 V|5|5|
|10 ms|1,179 V|2,364 V|4|4|

Les 25 cas à tension suffisante passent la condition MR dans chacune des deux hypothèses de PG actif. Aucun des 25 cas avec PG indisponible ne la passe. Les autres cas sortent du domaine du test logique et exigent une vérification du superviseur en sous-tension. Le tableau montre les tensions du modèle. Il ne prouve pas l’état interne du processeur. La charge réelle dépend fortement de l’activité du S3 et des chemins de retour.

Le [calcul de décharge](decharge.csv) complète les essais. L’[AXP2101](https://datasheet.lcsc.com/datasheet/pdf/4f32bb3c83a61e426b4e09c536b24324.pdf) prévoit dans REG25 bit 3 un délai configurable de 4 ms après désactivation de PWROK. Ce délai ne constitue pas un temps garanti de maintien de SYS ni de remise à zéro du S3. À 22 µF et 100 kΩ avec le pont, 3,365 V deviennent encore 3,357 V après 4 ms.

## Affectation et validation

[Chiffrage exploratoire](budget.csv) à hypothèses H54. Transférer U81 de SYS à V33, retirer R11, passer R14 à 100 kΩ vers masse et convertir C12 en découplage 100 nF si le bilan des capacités reste conforme. L’économie d’une pose et d’un code est conditionnée à la preuve que les sécurités surveillant SYS restent assurées. Si la surveillance SYS demeure indépendante, étudier un second superviseur et son découplage. Les 104 ou 106 positions n’incluent pas la refonte des sécurités caméra et ne constituent pas une BOM finale.

TP4 sur CHIP_PU devient un point d’observation uniquement, car la sortie du superviseur est push-pull. Ne pas la court-circuiter. Réserver TP24 à PG et MR pour le reset de service via collecteur ou drain ouvert. Pour la ROM, imposer BOOT sur TP3, maintenir GPIO46 au niveau compatible, actionner MR, respecter tout le délai de relâchement du superviseur et vérifier les instants de lecture des straps. Tester effectivement la programmation native sur module vierge.

Au banc, enregistrer simultanément PWRON, PWROK, EN, SYS, V33, PG, CHIP_PU, MCLK et les rails caméra. Refaire le scénario en charge, hors USB, bouton bloqué, blocage CPU, watchdog, batterie faible, PMIC vierge et rebranchement. Vérifier la libération de la touche avant nouveau départ, le front de PG, la durée de MR et le comportement de la caméra avant que le superviseur interrompe le séquencement. Le signal de mise en sécurité des rails doit fonctionner sans intervention de l’ESP. Aucun changement de carte à ce stade.

Rejouer coupureH55.cir dans LTspice puis python3 -B controle.py et python3 dimensionnement.py. Voir H50 pour le modèle TI du convertisseur et H22 pour les essais du superviseur.
