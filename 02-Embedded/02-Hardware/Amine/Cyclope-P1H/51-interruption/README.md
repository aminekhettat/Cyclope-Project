# H51 · Utiliser la touche native du PMIC

**Premier choix pour le prototype de validation.** Conserver SW1 et D6 sur PWRON. B1 est lu par l’AXP2101. Son interruption alerte GPIO1 RTC du S3. Distinguer une alerte de charge et une pression en lisant les registres. B2 et B3 restent des contacts directs. Étudier GPIO44 pour B2 seulement si la réception UART0 est réservée ou isolée en production. Conserver GPIO2 pour B3. Ne pas supprimer l’accès ROM USB. Réserver trois entrées analogiques adaptées ou revoir l’allocation avant gel.

## Ce qui existe et ce qui change

La [parité de cinq réseaux](parite.csv) compare un nouvel export XML de P1E avec son relevé de carte. U1.30 reçoit déjà SW1 protégé, U1.38 aboutit à TP20 et R6 de 4,7 kΩ. R6.2 rejoint ALDO4 avec EN de U3. PWROK U1.29 est libre. Les [10 erreurs ERC](p1e-erc.rpt) touchent les broches U1 4, 5, 8, 9, 21, 22, 25, 26, 32 et 35. Vérifier les quatre paires FB/LX et les fonctions GPIO1 et SW du PMIC avec les sorties usine avant de marquer une broche inutilisée. [DRC et parité KiCad](p1e-drc.rpt) sur copie du témoin sans écart. Ces résultats ne qualifient pas la nouvelle variante.

Proposition de déplacer R6.2 sur le domaine logique ESP 3,3 V et de tester PWROK vers EN via 10 kΩ et 330 kΩ en rappel bas. Autre candidat plus court, conserver EN sur ALDO4 si la configuration usine lui garantit une activation autonome et une coupure indépendante. Vérifier d’abord la source d’ALDOIN. Si elle provient de V33 comme envisagé en H48, commander V33 par ALDO4 crée une dépendance circulaire et interdit cette variante. Dans les deux cas, R6 sur un V33 éteint peut tirer IRQ bas et provoquer un redémarrage PMIC. Ne pas changer le schéma tant que ce cas reste possible.

|Comparaison au périmètre de H48|Pièces codées|Références|
|---|---:|---:|
|H48 sans verrou, commande incomplète|103|45|
|IRQ native et pont PWROK|105|46|
|Double diode et pont PWROK|107|47|

[Repères](pieces.csv) et [prix hors assemblage](budget.csv). La première commande économise deux poses et une référence par rapport au partage par diode. P1E comptait 84 pièces et 34 références, P1G 208 et 66. Les deux projections ci-dessus excluent les remaniements communs de surveillance ADC, isolation caméra et sécurité encore à résoudre. Ces chiffres ne constituent pas une BOM commandable.

## Contrat PMIC et ESP32

La [documentation AXP2101 V1.4](https://datasheet.lcsc.com/datasheet/pdf/4f32bb3c83a61e426b4e09c536b24324.pdf), sections 6.5.4, 6.12 et 6.13, permet d’étudier ces réglages. Ne pas écrire une valeur complète sans lecture et vérification des autres bits.

|Fonction|Champ candidat|Contrôle sur lot indispensable|
|---|---|---|
|Appui court, long, descendant, montant|REG41 bits 3 à 0, états REG49 correspondants|Mesurer ordre et exclusivité, latence, rebonds et accumulation des fronts.|
|Délais|REG27 bits 5 à 4 à 10 pour 2 s, 3 à 2 à 10 pour 8 s, 1 à 0 à 11 pour 2 s|Vérifier tolérances, valeurs de POR et comportement en veille. Le défaut annoncé pour OFFLEVEL est 6 s.|
|Secours|REG22 bit 1 activé, bit 0 à zéro selon la table. REG10 bit 2 concerne 16 s|La prose cite aussi REG22 bits 3 à 2. Mesurer arrêt et reprise sur VBUS et batterie, processeur bloqué.|
|Réveil|REG20 source de démarrage, REG26 bit 4 en sommeil AXP|La source IRQ basse prolongée au-delà de 16 ms est personnalisable. Exiger confirmation du profil usine, y compris avant code.|
|Surveillance|REG40 à 42 et REG48 à 4A|Lire tous les états, traiter la sécurité et capturer les causes avant acquittement W1C limité aux événements lus. Relire jusqu’au retour haut avec délai borné.|

En veille profonde ESP, garder le PMIC opérationnel si requis pour surveiller B1. Un événement USB autorise uniquement une lecture silencieuse et le retour en veille. L’IRQ peut déjà être basse à l’endormissement. Ne jamais réarmer sur bas sans purge des causes, contrôle de libération et traitement d’une course entre la dernière lecture et le sommeil. Si la ligne reste basse, ne pas tourner en boucle. Appliquer le repli sûr et surveiller la libération avec temporisation bornée. Un watchdog ne garantit pas la coupure de l’alimentation.

[Modèle logique](automate.py) et [1 024 combinaisons](injections.csv). Le modèle suppose un état d’armement conservé et une preuve de fraîcheur du geste. Ces deux booléens ne sont pas fournis directement par REG49. Les bits mémorisés seuls ne donnent ni l’ordre ni l’âge des événements. En cas d’ambiguïté rester désarmé. Lors d’un vrai démarrage à froid consécutif à un secours, cette règle peut exiger un second geste. Vérifier la possibilité d’un seul geste sans accepter une touche déjà bloquée. Les gestes de H50 valident la logique utilisateur, la touche gérée par le PMIC exige cette qualification supplémentaire.

## Essais électriques

[48 cas PWRON](bouton.csv). Avec 100 pF supposés, 70 à 130 kΩ de rappel interne, VINT supposée entre 1,8 et 4,2 V et contact à 2 Ω, les 24 cas de fuite équivalente à 1 ou 100 MΩ passent les seuils statiques. À 330 kΩ, un cas sur douze échoue, puis cinq sur douze à 100 kΩ. À VINT 1,8 V et 130 kΩ, il faut plus de 338 kΩ vers la masse pour rester au-dessus de 1,3 V. Tester humidité, contamination, TVS et vieillissement. L’équivalent résistif ne simule pas une décharge IEC.

[48 cas IRQ](irq.csv). Sortie assimilée à un interrupteur de 100, 500 ou 1 500 Ω, ligne à 100 pF, R6 à ±1 %, GPIO à 3 ou 3,6 V. Les douze cas avec rappel sur V33 passent avec une marge minimale de seulement 19 mV à forte résistance de sortie. Les douze avec rappel parasite de 30 kΩ passent en régime établi. Le rappel sur 1,8 V échoue douze fois sur douze. Domaine éteint, une polarisation parasite hypothétique de 100 kΩ à 3,3 V injecte jusqu’à 31,4 µA. Aucune valeur de résistance de sortie ou de fuite interne n’est garantie par cet essai. Mesurer VOL, VIH, courant inverse et absence de redémarrage. Contrôler particulièrement la première mise en charge sur carte vierge.

Reproduire avec LTspice sur les deux .cir, puis python3 -B controle.py, python3 automate.py et python3 budget.py. Les modèles du PMIC sont des hypothèses explicites. Le diagnostic et les registres ne sont pas simulés par un modèle fabricant. Les essais produit V1, V2, V7, V8, V9, V10, V12 et V18 restent ouverts.
