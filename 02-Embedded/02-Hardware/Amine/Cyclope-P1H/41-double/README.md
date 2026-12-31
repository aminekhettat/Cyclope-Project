# H41 · Contrôle de marche par trois sorties à drain ouvert

**Décision.** Écarter cette architecture comme cible produit. Elle retire U83 mais porte la projection à 124 pièces et laisse une panne unique autoriser la mise sous tension. Retenir deux enseignements pour la suite. La détection physique de l’appui doit rester indépendante du signal qui efface les mémoires. L’ouverture d’une liaison de commande doit rendre le démarrage impossible.

[Schéma KiCad](Verrou.pdf) · [Nomenclature du bloc](nomenclature.csv) · [Catalogue](catalogue.csv) · [Calculs](marges.txt) · [Simulations](bilan.txt) · [AMDEC](AMDEC.csv)

## 1. Logique de fonctionnement

Le chargeur AXP2101 reste autonome. Le rail SYS alimente le TPS63802. Le signal EN du convertisseur vient de R89 et R85. Il faut relâcher les trois sorties qui le tirent à la masse par R416 pour démarrer. Aucune commande ne vient de VBUS. Cette séparation fonctionnelle reste à vérifier avec les bus USB, caméra et PMIC réellement raccordés.

|Voie du [TPS386000](https://www.ti.com/lit/ds/symlink/tps386000.pdf)|Entrée surveillée|Effet|
|---|---|---|
|1|SYS divisé et STOP_N sur MR|SAFE efface les deux mémoires de U82 en cas de défaut ou d’arrêt logiciel. R415 est nécessaire car MR n’a pas de rappel intégré.|
|2|MEM de U82|La bascule a vu un relâchement avant le front de DEM.|
|3|DEM du [TPS3424](https://www.ti.com/lit/ds/symlink/tps3424.pdf)|La durée de marche volontaire est atteinte. La coupure forcée de DEM interdit EN même si MEM reste haut.|
|4|SYS divisé|Une sous-tension retire directement l’autorisation. SENSE4H est à la masse.|

Les quatre temporisations CT sont ouvertes pour 14 à 24 ms de délai de libération. Le chien de garde ne participe pas à la sécurité. WDI est à la masse et WDO non raccordé. L’entrée KILL reçoit son rappel de MEM via 330 kΩ et PG peut l’abaisser. La phase de masquage de PG reste ouverte dans l’AMDEC. Le TPS386040 à sorties push-pull provoquerait des conflits sur les trois sorties communes. Ne pas le substituer. Le TPS386000RGPR C702221 comptait 750 unités au relevé contre 14 pour le TPS386040RGPR.

Le contact brut PB remplacerait APPUI en entrée de R301 du [préavis H32](../32-preavis/README.md). Le niveau logique lu sur GPIO44 devient haut à l’appui. La grille de Q301, son courant à température et cette inversion doivent être validés en intégration. Le changement de firmware reste une allocation. Le contact ne doit jamais provoquer une remise en marche tant qu’il reste appuyé après arrêt ou panne.

## 2. Détection d’un faux appui sans intervention du porteur

Avec une liaison directe entre R84 et PB, un arrêt prolongé vide C81 par R83 et maintient aussi PB bas. Lorsque SAFE remonte, le seuil montant de U82 peut être atteint avant celui de PB. Si le premier délai du contrôleur expire dans cet intervalle, MEM peut être validée sans appui humain.

Dans [course](course.csv), le contact reste ouvert. Le test suppose un front initial reconnu et place l’expiration du délai 2 à 50 ms après la libération de SAFE. Le point de reconnaissance tardive de PB à 0,8 SYS est une borne d’étude. Chaque grille comporte 72 cas, avec seuils de REL à 35 ou 75 %, capacité de 350 ou 560 nF et SYS de 3,16 ou 4,8 V.

|Liaison|Autorisations indues|Observation|
|---|---:|---|
|Directe|24|PB suit la décharge de REL.|
|D411 seule|25|Le rappel interne supposé de 1 MΩ ne suffit pas face aux fuites imposées.|
|D411 et R411 de 100 kΩ|0|PB reste au moins à 91,3 % de SYS dans les conditions d’essai avant la remontée de SAFE.|

Pour la [BAT54H](https://assets.nexperia.com/documents/data-sheet/BAT54H.pdf), cathode 1 côté PB et anode 2 côté R84, SOD123F. La diode permet de vider REL lors d’un appui réel. Le modèle élémentaire impose 1 µA vers la masse et 2 µA supplémentaires de PB vers la branche de REL dans les modes isolés. Vérifier la dispersion de la chute directe et des fuites à chaud. Une diode ouverte peut empêcher la reconnaissance d’une touche coincée.

## 3. Autorisation et coupure

Les bancs LTspice 26.2.1 utilisent des équivalents comportementaux, sans macromodèle constructeur pour cette chaîne. Le courant de fuite de chaque drain libéré atteint ±300 nA dans la fiche. Le [TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf) spécifie EN bas à 0,4 V au plus et haut à 1,2 V au moins. Son seuil montant minimal de 1,07 V indique un risque de démarrage, sans prouver une sortie de 3,3 V.

- [Fenêtre initiale](fenetre.csv), 192 cas. Le couple de 68 et 47 kΩ à 1 % avec 9,5 nF laisse atteindre 0,406 V à froid avec la fuite supplémentaire de 1 µA.
- [Précision](precision.csv), 128 cas. Avec 66,5 et 45,3 kΩ à 0,1 %, C411 de 10 nF ±5 % et couplage USB de 2 pF, maximum à froid 0,398 V et minimum utile 1,220 V dans la grille. La fiche de U81 conditionne la garantie de démarrage autour de 0,9 V à une montée de SYS d’au moins 15 µs/V. La première grille et la seconde imposent la haute impédance sous 0,9 V, puis un drain équivalent de 400 Ω. Ce modèle ne borne pas la tension réelle sous toutes les charges.
- [Courant de décharge](drain.csv), 192 cas. Avec 20 Ω supposés et une liaison directe, la pointe calculée atteint 99,7 mA. Le modèle ne limite pas le courant interne. La fiche de U81 fixe 5 mA comme maximum absolu. Avec R416 au minimum de 990 Ω, maximum de 1,984 mA pour les hypothèses de 20 et 400 Ω. Le dernier franchissement de 0,4 V intervient au plus 25,5 µs après la commande de décharge. Le délai interne réel de détection est à ajouter.
- [Contact direct](appui.csv), [contact isolé](isole.csv) et [ensemble avec R416](ensemble.csv), 32 cas chacun. Huit scénarios, dont contact prémaintenu, maintien jusqu’au forçage, menu, arrêt logiciel, panne, absence de PG au démarrage et commande maintenue à travers un reset. Les changements de SYS simulent les branchements successifs. Les fronts de DEM sont prescrits aux bornes de H32. Ce test des mémoires ne modélise pas la logique interne de U84. Dans les 32 essais finaux, EN reste sous 0,097 V avant commande et en fin d’essai. Un bouton se coinçant après armement peut encore imiter un premier appui. L’absence de PG laisse subsister environ 0,47 à 0,48 s d’activité avant abandon dans les scénarios correspondants.

## 4. Panne déterminante et décision produit

Dans les [320 essais d’ouverture](panne.csv), remplacer chaque élément successivement par 1 TΩ ou laisser 15 pF parasites à la place de C411. Pour les 64 cas de référence, EN descend sous 0,102 V après arrêt. Avec R416 ouverte, **les 64 cas dépassent 1,07 V avant tout ordre**. EN atteint 2,004 V avant commande et 2,005 V après arrêt. Cette panne suffit pour refuser l’architecture. R85 ouverte et C411 ouverte dégradent le maximum à froid au-delà de 0,92 V. Avec C411 ouverte, 32 cas sur 64 perdent la marge haute. R89 ouverte interdit la marche dans les 64 cas.

La grille de calcul de [marges.py](marges.py) tient compte de deux entrées SENSE à ±25 nA chacune. Le pont de 33 kΩ et 4,99 kΩ donne un seuil descendant de 3,008 à 3,083 V et une remontée possible jusqu’à 3,159 V à ±0,1 %. L’hypothèse élargie à ±0,25 % porte la remontée à 3,167 V, au-delà de la condition d’essai SYS = 3,16 V. À ±0,5 %, le maximum calculé de EN atteint 0,4003 V avec 1,2 µA de fuite avant activation des drains. Les écarts élargis sont des sensibilités, sans qualification en température.

Le pont et le maintien de EN bas demandent à eux seuls environ 153 µA sous 3,7 V, soit environ 110 mAh en 30 jours à tension constante. Ajouter les circuits actifs, le PMIC et les fuites réelles. [À périmètre H37](../37-comparatif/README.md), hors RGB, U83 et C86 disparaissent. Le total passe de 51 codes et 118 poses à 53 codes et 124 poses pour 13,42 à 21,19 USD de composants. Les rectangles cumulés augmentent de 28,93 mm². Le bilan ne justifie pas cette substitution.

## 5. Vérifications et reproduction

Les huit fichiers .cir totalisent 1 144 exécutions déterministes, avec recouvrement entre variantes. Les lancer en mode batch LTspice puis exécuter python3 controle.py. Les résultats CSV sont exprimés en unités SI. Le fichier bilan.txt donne pour panne le mode, les maxima à froid et avant ordre, le minimum en marche, le maximum après arrêt et les nombres de franchissements avant commande et de pertes de marge en marche.

Lancer python3 empreinte.py, python3 schema.py, python3 placement.py puis python3 marges.py avec KiCad 9. L’empreinte RGP20 est spécifique au dessin TI de la fiche SBVS105F, PDF pages 38 à 40, plage centrale de 2,15 mm, pas de 0,5 mm et pastilles de 0,28 × 1 mm. La pâte centrale est répartie en quatre ouvertures carrées de 0,90 mm pour 70,1 % de couverture, sans via traversant. Faire valider le pochoir et les angles avant toute réutilisation. Aucun modèle 3D qualifié pour ce témoin rejeté.

Le placement temporaire du bloc seul sur 42 × 19 mm utilise quatre couches, les résistances et condensateurs sont en 0402 ou 0603. ERC sans violation, 84 broches reliées vérifiées. Aucune erreur de parité ou de géométrie à 0,15 ou 0,20 mm. Les 58 connexions internes ouvertes donnent un code DRC 5. Le contour ne constitue pas un placement complet de la monocarte. Aucune modification du produit, aucun essai physique et aucune validation PCBA ou ESD.
