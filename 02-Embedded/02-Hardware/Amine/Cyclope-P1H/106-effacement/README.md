# H106 · Perte du cœur caméra et du 3,3 V

**Décision.** Conserver U153 TLV75515P comme référence. Le TPS74515-Q1 offre une inhibition matérielle utile sur perte profonde du cœur. Il manque les défauts de faible amplitude et les défauts de nappe. Son remplacement seul ne permet pas de valider la sécurité. La reprise sans nouvel ordre et le retour de courant vers le WROOM restent ouverts. Aucun changement de la carte produit.

[Schéma du banc](DVP.pdf) · [Contrôles du cœur](coeur.csv) · [Retour vers V33](injection.csv) · [Passages sous seuil](passages.csv) · [AMDEC](AMDEC.csv)

## 1. Surveiller la tension locale sans ajouter de superviseur

La variante remplace U153 par le [TPS74515PQWDRVRQ1 de TI](https://www.ti.com/lit/ds/symlink/tps745-q1.pdf), LDO fixe de 1,5 V à décharge active. EN_CORE conserve son rappel de 4,7 kΩ à la masse. R106 de 10 kΩ relie EN_CORE à CLR_CAM. Le drain ouvert PG de U153 peut ainsi forcer à zéro les deux entrées CLR de U601, sans court-circuiter le GPIO. Conserver la surveillance amont et aval, les deux fronts H60, la porte XCLK et la commande de reset H105. Garder la protection d’entrée existante et qualifier le courant inverse conformément au §8.1.5 de la fiche TI.

Le [banc LTspice](coeurH106.cir) place les deux bascules en marche avant le défaut. La consigne EN_CORE reste haute. À 5 µs, la tension du cœur descend pendant 10 µs, reste au minimum pendant 7 µs, puis remonte en 10 µs. GPIO11 et la commande d’armement restent hauts au retour pour exposer une reprise. La prochaine impulsion volontaire intervient à 215 µs puis une deuxième à 217 µs. Les délais de démarrage initiaux sont comprimés pour vérifier la logique seule.

| Défaut | Inhibition durable sur les deux scénarios PG |
|---|---:|
|Perte locale à 0 V|2/2|
|Chute à 1,27 V|2/2|
|Chute à 1,33 V|1/2|
|Chute à 1,41 V|0/2|
|DVDD coupé dans la nappe, sortie LDO à 1,50 V|0/2|

Les cinq témoins sans PG laissent RUN actif. Les cinq scénarios détectés sur dix inhibent XCLK et maintiennent le reset jusqu’au second front demandé. Même dans ces cas, XCLK passe sous le repère de 0,54 V entre 1,75 et 15,95 µs **après** le passage du cœur sous 1,425 V. Ces simulations ne justifient aucune tolérance du capteur à cette exposition.

**Portée du modèle.** Les rails sont imposés. Aucun modèle constructeur compatible et vérifié du TPS74515-Q1 n’a été utilisé. Le générateur calcule le passage du seuil local, puis commande le drain ouvert. Les seuils de descente de 86 à 93 % valent 1,290 à 1,395 V. Même le seuil le plus haut est inférieur à 1,425 V. Les retards de 1,5 et 10 µs et les reprises de 135 et 178 µs sont des sensibilités dérivées des mesures TI à 10 % de surcommande, avec seuil de remontée à 96 %. Ils ne bornent pas les creux courts. Le contact PG représente 300 Ω et le circuit logique reprend les approximations de H105, y compris les avertissements de géométrie des MOS. Une charge de 15 à 60 pF derrière 10 kΩ ajoute 0,15 à 0,60 µs de constante de temps. Vérifier également l’effacement quand EN est relâché et quand VIN disparaît.

## 2. Chute de V33 et commandes toujours alimentées

Les [54 cas](v33H106.cir) supposent les onze retours vidéo déjà isolés. V33 démarre à 3,3 V et se décharge sur 1, 6 ou 33 Ω avec 16 ou 44 µF. Un chemin correspond à un rappel alimenté par DOVDD, une chute supposée de 0,3 V et 1 550 Ω au total. Deux chemins représentent SDA et SCL. Le troisième ajoute RESETB relâché. Le quatrième force un cas défavorable de conduction supplémentaire de type PWDN, sans l’attribuer à la diode orientée de H60. La source IO de 2,884 V est maintenue ou déchargée avec une constante de 150 µs.

|DOVDD|Pic maximal total|Charge maximale en 10 ms|
|---|---:|---:|
|Maintenu|6,651 mA|66,38 µC|
|Décharge après 10 µs|4,613 mA|0,670 µC|
|Décharge immédiate|4,225 mA|0,604 µC|

Trois rappels maintenus avec 33 Ω et 16 µF laissent 155 mV sur V33 à 10 ms. Cette tension dépasse les 100 mV de la condition d’isolement sur rail bas des [TXU0104](https://www.ti.com/lit/ds/symlink/txu0104.pdf). L’hypothèse initiale d’isolement par le seul niveau d’alimentation devient insuffisante. Même deux rappels donnent plus de 100 mV dans ce cas. Le courant réel admissible par broche et le comportement intermédiaire ne sont pas établis. La loi RC et l’asymptote avec les rappels actifs sont contrôlées indépendamment dans controle.py.

## 3. Risque de reset du WROOM pendant une capture

Le [MAX811T](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX811-MAX812.pdf) de H56 présente un seuil de 3,00 à 3,15 V sur −40 à +85 °C. Le délai de 20 µs est typique à 125 mV de surcommande. Il ne garantit pas un filtrage de 20 µs.

- Sur le [croisement H101](../101-croisement/README.md) à source haute et pont bas, la tension au WROOM atteint 3,043 V. La trace interpolée reste 18,681 µs sous 3,15 V. Au convertisseur le minimum vaut 3,106 V et le plus long passage sous 3,15 V dure 9,552 µs. La position électrique de U81 entre ces points compte. Relever simultanément U81.4, U81.2, U81.3 et la tension aux bornes du WROOM. Aucune conclusion de déclenchement sans mesure.
- Sur source basse et pont haut, le plus long creux sous 3,15 V ne dure que 75 ns au WROOM. Les [42 contrôles par tranches](reset.csv) incluent aussi les profils H07, H97 et H99. Distinguer une tranche touchée d’une durée continue.
- Pour une chute libre RC entre 3 et 2 V, seuil inférieur de fonctionnement du [SN74HCS74](https://www.ti.com/lit/ds/symlink/sn74hcs74.pdf), le [budget](delais.csv) donne 6,49 µs à 1 Ω et 16 µF. On ne peut pas garantir l’effacement matériel par la seule réaction du WROOM. Après rétablissement, ne pas autoriser la capture avant une nouvelle qualification complète des rails et des commandes.

## 4. Coût, place et fabrication

[Budget](budget.csv) à périmètre commun avec deux condensateurs de 1 µF et R153. Le TLV75515P demande quatre poses, 20,56 mm² de rectangles et 0,178 à 0,294 USD. Le TPS74515-Q1 avec R106 demande cinq poses, 16,11 mm² et 0,695 à 0,737 USD. Le gain estimé de 4,45 mm² dépend de l’empreinte retenue. La résistance est un code déjà utilisé. Le LDO proposé annonce 25 µA typiques à vide, 0,1 µA typique à l’arrêt. À 80 mA avec 3,3 V en entrée, la dissipation théorique atteint 144 mW hors protection. Aucun gain d’autonomie démontré.

Le [relevé JLCPCB](catalogue.csv) inclut les alternatives TPS745 en DRB, TPS746-Q1 et TPS3808G15. Le [TPS746-Q1](https://www.ti.com/lit/ds/symlink/tps746-q1.pdf) conserve les mêmes limites de seuil PG. Le [TPS3808G15](https://www.ti.com/lit/ds/symlink/tps3808.pdf) surveillerait un point distinct à 1,40 V nominal et ajoute un circuit. Aucun ne résout à lui seul le creux à 1,41 V.

KiCad 9, vérification des 20 broches de la feuille, ERC sans message. Projection temporaire à quatre couches, quatre composants 0402 et un WSON. Zéro violation de géométrie et de parité aux jeux de 0,15 et 0,20 mm. Les dix connexions ouvertes sont attendues sur ce placement sans pistes. La géométrie DRV de H56 est une approximation à confirmer sur le plan dédié. Valider notamment la pâte, la plage thermique et au moins 0,47 µF effectif en sortie après déclassement. Aucune libération pour fabrication.

## Reproduction

Lancer defaut.py et retours.py puis les deux fichiers cir sous LTspice 26.2.1. Exécuter controle.py puis reset.py DOSSIER_RAW avec les fichiers de H101. Les tables de synthèse par tranches sont utilisables sans les traces binaires. Régénérer le banc par kicad.py puis budget.py avec pcbnew et kicad-cli.
