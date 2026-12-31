# 53 · Reprise de charge et limites des entrées de commande

**Écarter le passage isolé de R17 à 39,2 kΩ.** Conserver [52B](../52-retours/README.md) comme témoin d'étude. La reprise de charge après surtension et la tenue des entrées restent ouvertes. Aucun changement de nomenclature. Ne pas fabriquer ni injecter les défauts simulés sur le produit.

## Pourquoi la valeur de R17 seule ne suffit pas

U2 compare une fraction de USB5 à deux seuils. En montée il coupe sa sortie VBUS. En descente il attend une tension plus basse avant de reprendre. Cette différence est l’hystérésis. Si le câble reste branché, la tension peut rester entre les seuils. La charge peut alors rester interrompue même si le chargeur fournit de nouveau 5 V. Ce phénomène concerne la charge. L'autorisation de démarrer la caméra doit rester indépendante.

Avec K = 1 + R17/R18, sans erreur des résistances ni courant de fuite, la reprise garantie à 5,25 V impose K > 5,25/1,076 = 4,879. Couper au plus tard à 5,50 V impose K ≤ 5,50/1,223 = 4,497. **Aucune valeur ne satisfait les deux conditions.** Le second critère suppose une chute négligeable dans U2 à faible charge et vise la plage de fonctionnement de U103. Même cette analyse statique favorable exclut le compromis. Les retards de coupure et l'énergie transmise restent à calculer.

Sources constructeur utilisées pour ces critères

- [TPS25947, sections 6.1, 6.3, 6.5 et protection contre les surtensions](https://www.ti.com/lit/ds/symlink/tps25947.pdf). Seuils montants de 1,183 à 1,223 V et descendants de 1,076 à 1,116 V. Limites absolues des broches 1 et 2 de 6,5 V chacune. Plages recommandées jusqu'à 5 V sur EN et de 0,5 à 1,5 V sur OVLO. La note 2 du §6.3 recommande au moins 350 kΩ en tirage haut EN pour les alimentations supérieures à 5 V ou susceptibles d’inversion. R4 vaut 24,9 kΩ. Clarifier ce point avec TI pour les usages en pont et les défauts étudiés.
- [LM393LV, sections 5.1 et 5.3](https://www.ti.com/lit/ds/symlink/lm393lv.pdf). U103.8 est directement reliée à VBUS. La limite recommandée est 5,5 V et le maximum absolu 6 V. La protection du chargeur U101 ne protège pas cette dérivation.

## LTspice 26.2.1

[Reprise après défaut](reprise53.csv) · [Circuit](reprise53.cir) · [Journal](reprise53.log)

|R17|Seuil de coupure simulé|Seuil de reprise simulé|Blocages à 4,75 V / 5 V / 5,25 V sur 8 cas chacun|
|---|---|---|---|
|34,8 kΩ|5,288 à 5,491 V|4,808 à 5,011 V|0 / 6 / 8|
|39,2 kΩ, essai uniquement|5,807 à 6,031 V|5,281 à 5,503 V|0 / 0 / 0|

Les 48 cas croisent deux valeurs, trois tensions, deux extrêmes opposés des résistances à 0,1 %, deux signes de fuite à 100 nA et deux paires de seuils. Un interrupteur hystérétique idéal mémorise le défaut à 6,3 V. La remise à zéro de USB5 libère les 48 cas. Le modèle calcule la commande et ne simule ni la tension réelle de sortie ni le démarrage interne du circuit. Dans la variante, une rampe lente peut atteindre 6 V avant l'ordre de coupure. Le comptage ne prédit aucune probabilité.

[Insertion](pont53.csv) · [Circuit](pont53.cir) · [Journal](pont53.log)

Le modèle du [lot 45](../45-entree/README.md) reçoit les deux ponts nominaux de 52B, avec 3 pF supposés sur chaque entrée et sans limitation interne. Les 48 cas par tension explorent câble, source, parasites et capacité effective. Les valeurs 9 et 20 V représentent des défauts hors usage.

|Source|Maximum U2.5|Maximum U2.1|Maximum U2.2|U2.1 au-delà de 6,5 V|
|---|---|---|---|---|
|5,25 V|7,159 V|2,051 V|1,598 V|0/48|
|9 V|12,273 V|3,517 V|2,740 V|0/48|
|20 V|27,274 V|7,815 V|6,088 V|17/48|

À 5,25 V, 23 fronts sur 48 dépassent même 1,223 V sur OVLO. La durée de qualification, l’état initial et la disponibilité du comparateur restent inconnus pendant l’insertion. On ne peut donc pas compter ces fronts comme des interruptions de charge. À 20 V continus les ponts donnent environ 5,73 V et 4,46 V. Les deux valeurs sortent du domaine recommandé. À 22,69 V environ, EN atteint déjà son maximum absolu, avant le maximum absolu de 28 V de l’entrée de puissance. La TVS seule ne permet pas de conclure à la tenue des commandes. Ces essais ne couvrent pas les décharges IEC 61000-4-2.

## Contrôle KiCad et vérification système

Lancer python3 controle.py avec KiCad 9.0.8 et pcbnew. Le script teste sur copies temporaires les deux valeurs de R17, identifie la variante comme TEST sans référence d'achat, vérifie les quatre valeurs et seize broches dans le schéma et le cuivre. Zéro violation ERC, DRC, parité ou connexion ouverte pour le [témoin](Temoin-drc.rpt) et le [cas limite](Limite-drc.rpt). Exécuter les deux fichiers .cir puis python3 essais.py pour régénérer les mesures du [bilan](bilan.txt).

Pour IN16 à IN18, exiger une protection amont qui tienne le défaut entretenu et limite aussi la tension des commandes. Vérifier la tension admissible de chaque dérivation VBUS. Tester d’abord sur émulateur isolé avec limite de courant et seuils d’arrêt définis sous les limites constructeur. Observer USB5, U2.1, U2.2, VBUS, CE_N, RUN et le courant de charge. Après un défaut admissible, vérifier la reprise de charge si la température le permet, le maintien à l’arrêt sans appui et l’indication correcte de l’état de charge en marche. Refaire en charge interdite par la CTN. Conserver les traces datées et les incertitudes.
