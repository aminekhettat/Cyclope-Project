# H56 · Détecter la perte de EN même si PG ne réagit pas

**Décision de revue.** Tester le TPS3808G01DRVR sur EN, en complément de la surveillance de V33. Cette voie permet de demander la remise à zéro même si PG reste relâché après la désactivation du convertisseur. Elle dépend toujours de la chute réelle de PWROK et de EN. Elle ne résout pas la situation où le PMIC ne coupe jamais ou se rallume indéfiniment. Le profil de l’AXP et la protection de la caméra avant le premier code restent bloquants.

[Exigences V2, V7 et V9](exigences.md) · [Feuille de banc](Signal.pdf) · [Nomenclature du banc](nomenclature.csv) · [AMDEC](AMDEC.csv) · [Résultats](bilan.txt)

## Chemin électrique

PWROK passe par R89 de 10 kΩ vers V33_EN. R85 et R56 forment un diviseur de 280 et 150 kΩ vers la masse. Le point milieu EN_SENSE alimente l’entrée du nouveau superviseur U56. Il voit 0,405 V pour EN à 1,161 V nominal. Ce calcul ne traite pas la tolérance de l’AXP comme connue. Le pont tire 7,7 µA à 3,3 V. La [fiche TI du TPS3808](https://www.ti.com/lit/ds/symlink/tps3808.pdf) indique 2,4 µA typiques pour la famille. Ajouter la variation réelle de charge de PWROK au bilan de veille. Vérifier la tension imposée au PMIC à chaud, sa capacité de commande et sa fonction de surveillance de broche dans REG25.

Les sorties à drain ouvert de U56 et du [TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf) se rejoignent sur PG_MR. Le [MAX811T](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX811-MAX812.pdf) surveille V33 et applique le reset via CHIP_PU. Une seule des deux sorties basses suffit. PG_MR ne fournit plus une indication indépendante du convertisseur. Observations simultanées requises sur TP22, TP23, TP24, TP5 et TP4. TP4 est une sonde seule. Un contact de service à drain ouvert sur TP24 peut commander MR. Le comportement en panne haute impédance de PG est couvert par le modèle, un court-circuit de PG à V33 reste dangereux.

CT de U56 est ouverte pour obtenir un maintien de reset de 12 à 28 ms après libération. Le [maintien du MAX811T](../55-secours/README.md) ajoute ensuite 140 à 560 ms lorsque V33 reste valide et les deux sources sont libérées. Le délai combiné calculé de 152 à 588 ms est conditionnel. Vérifier le temps réel de démarrage, l’armement de B1 et le comportement de la ROM. Aucune mémorisation matérielle d’un état de marche.

## Comparaison LTspice

336 conditions sur quatre bancs, avec modèles de charge et seuils dérivés des fiches. Aucun macromodèle de l’AXP ni des deux superviseurs ne remplace la vérification physique. Les coins sont regroupés et ne représentent pas un produit cartésien exhaustif. Les deux chaînes sont évaluées par étages. Une tension admissible n’atteste pas que le processeur est réellement en reset.

1. [144 états statiques](seuil.csv). Sources de 1,8 et 3,3 V via 100 Ω ou 100 kΩ, 0,4 V via 100 kΩ et source déconnectée. Résistances à 1 %, biais EN supposé ±1 µA. Le G12 fixe, testé avec 1,7 µA de charge exploratoire sur SENSE, perd 6 mV sur le critère EN et 41 mV sur son propre seuil avec la source faible. Cette charge de fiche à 6,5 V ne constitue pas une caractérisation à 1,8 V. Le G01 réglable est évalué avec ±25 nA à SENSE et ±1,5 % de seuil plus 3 % d’hystérésis. Sur les cas actifs, marges minimales 213 mV sur EN et 37 mV au point milieu. La plus faible tension de PWROK quand la source est de 1,8 V est 1,384 V. La marge de 84 mV face à 1,3 V de seuil d’entrée de la broche est faible. Aucune garantie de charge du lot n’en découle.
2. [72 transitions de 4 ms](dynamique.csv). Chute vers 0 V, 0,4 V ou haute impédance. Avec 10 pF effectifs et PWROK flottant, il faut au plus 11,50 µs dans les cas étudiés pour passer sous 0,3789 V. Avec 1 010 pF, jusqu’à 235,33 µs. Les délais mesurés sont ceux du réseau RC, hors propagation interne et validation de la demande.
3. [96 coupures flottantes](rupture.csv). Le test impose au moins 20 µs sous 95 % du seuil minimal et vérifie le niveau initial. Ce critère est volontairement conservateur, évalué sur les 20 dernières µs de la coupure. Un cas en échec ne prouve pas une absence de reset réel.

|Capacité effective de SENSE|40 µs|100 µs|1 ms|4 ms|
|---|---:|---:|---:|---:|
|10 pF|8/8|8/8|8/8|8/8|
|110 pF|5/8|8/8|8/8|8/8|
|1 010 pF|0/8|2/8|8/8|8/8|

TI recommande un filtrage de 1 à 10 nF contre les parasites. Laisser C57 non montée sur le banc de détection rapide, puis comparer avec 1 nF et mesurer le bruit à proximité du convertisseur. Vérifier la capacité introduite par les sondes. La décision sur C57 dépend du délai d’arrêt réellement garanti et des essais CEM. Un filtre trop grand maintient aussi EN via le pont quand la sortie est flottante.

4. [24 essais de MR](mr.csv). PG indisponible, V33 retenu entre 3,16 et 3,6 V, rappel de 10 à 30 kΩ, fuite 3,3 µA et sonde de 20 ou 400 pF. La sortie de U56 est représentée par 0,4 V et une résistance série de 1 Ω, puis 1 kΩ en défaut et enfin une ouverture. Pour une commande de 12 ms imposée, les marges basses minimales sont 390 et 142 mV. La marge haute atteint au moins 846 mV après relâchement à l’arrondi près. La commande ouverte ne provoque pas de reset. Vérifier la durée de MR avec PG relâché et au banc sans CPU. Il faut en outre une inhibition des rails de la caméra indépendante du logiciel durant la chute de V33.

## Implantation d’essai et coût

La feuille illustre l’hypothèse de transfert de U81. Ne pas l’appliquer au produit sans maintenir la protection SYS. Dans l’hypothèse conservatrice, conserver U81 sur SYS et affecter la fonction de supervision V33 à un second MAX811T avec découplage propre. Le chiffrage réserve U221 et C221 supplémentaires. Le schéma final devra attribuer sans ambiguïté les deux fonctions et leurs alimentations.

[Comparaison](budget.csv) · [Projections par repère](projections.csv) · [Catalogue complémentaire](catalogue.csv) · [Repères à imprimer](reperes.csv). Les 107 poses avec transfert ou 109 avec SYS conservé restent à 47 codes contre 105 poses dans H54. La variante conservatrice ajoute environ 0,84 à 1,53 USD de composants. Prix indicatifs, hors assemblage. Les 47 codes sont couverts par les consultations H54 et H56. Aucun approvisionnement lancé. Les projections n’intègrent toujours pas toutes les corrections caméra et thermiques. C57 et R33 sont des emplacements non montés. Les 141 identifiants de la variante conservatrice comprennent les 30 points de test. Vérifier leur faisabilité sur la carte complète.

[ERC](erc.rpt), [DRC](drc.rpt), [contrôle à 0,20 mm](drc-020.rpt) et [parité](verification.txt) du bloc isolé. 32 connexions contrôlées. Zéro écart de géométrie ou de parité. Les 19 liaisons ouvertes sont attendues sur une projection temporaire sans pistes. [Onze repères](serigraphie.csv), passifs 0402 et quatre couches. Le pad 7 de U56 est à la masse. Le générateur reprend la géométrie des exemples TI DRV0006A et D avec plots périphériques de 0,45 × 0,30 mm à ±0,975 mm et une plage centrale de 1 × 1,6 mm. Les deux fenêtres de pâte de 0,82 × 0,63 mm sont une proposition à confronter à l’assemblage JLCPCB. La géométrie de l’empreinte générique présente localement est différente. Aucun via non rempli dans la plage de pâte.

Reproduire les .cir avec LTspice, puis python3 -B controle.py. Utiliser python3 empreinte.py, python3 schema.py, python3 placement.py, python3 budget.py et python3 reperes.py. Vérifier la fiche de la référence exacte avant mise en production. La feuille et la projection ne sont pas un dossier de fabrication.
