# H21 · Extinction du 3,3 V et remise en marche

**Écarter la décharge commandée par le seul complément de MEM.** Après un appui long, DEM retombe et le TPS63802 est inhibé, mais MEM peut rester haute. La broche 8 de U82 reste alors basse. Le transistor de décharge ne reçoit aucun ordre. Le comportement différent entre arrêt logiciel et appui long est reproduit sur les six coins du scénario forcé.

[Critères, résistances et reprise](DECHARGE.md) · [288 séquences](couplage.csv) · [Bilan du verrou](bilan_couplage.txt) · [AMDEC](AMDEC.csv) · [Rapports KiCad](kicad.csv)

## 1. Choix avant schéma

Pour la maquette de mesure, essayer R9 = 5,6 kΩ ±1 % C25908, R10 = 1 kΩ ±0,1 % C852624, R11 = 4,7 kΩ C25900 et comparer 220 nF C326836 à 1 µF sur C12. Aucune commande ni substitution dans P1E. Vérifier la réaction dynamique du TPS63802 avant choix. Dans le budget [H19](../19-monocarte/README.md), les trois résistances remplacent des 0402 sans augmenter le nombre de poses. L’option ajoute deux codes sur Ac et un sur B. La consommation supplémentaire du pont est de 450 µA en marche. Il ne faut pas la comptabiliser pendant un arrêt à V33 nul.

Le pont renforcé et le rappel PG réduisent la tension résiduelle. Ils ne constituent pas une fonction de sécurité indépendante. La caméra, le port USB et la jauge peuvent maintenir V33. Un chemin de retour de 200 µA suffit déjà à mettre en échec le mode 5. Garder les obligations d’isolement de [H13](../13-jauge/README.md), [H16](../16-dvp/README.md) et [H17](../17-coupure/README.md). La preuve de non-réveil après charge ou rebranchement reste ouverte.

## 2. Couplage avec le verrou H12

Les six bancs reprennent les huit scènes de [H12](../12-verrou/README.md), trois jeux de délais et deux cas de fuite. Le test impose SYS permanent, une alimentation 3,30 V commandée limitée à 0,40 A sans consommation utile, 88 µF, C12 de 1 µF et 0,6 ou 10,6 µA de retour. Le modèle de PG est couplé au cas de fuite. Le convertisseur comportemental ne reproduit ni UVLO, ni démarrage en limitation réelle, ni minuterie interne de PG. Le bloc de décharge du mode 2 est un interrupteur idéal avec résistance série et commande normalisée.

La colonne logique reprend les contrôles EN de H12. La colonne rail ajoute un tri distinct sur la tension avant appui, lors de la commande, à 4,18 s puis après le nouvel appui à 4,2 s. Les seuils de tri sont 0,30 V à l’arrêt et 3 V en marche. Le temps écoulé depuis l’arrêt varie selon la scène. Les maxima ci-dessous ne sont donc pas des mesures à délai constant.

|Mode|Logique conforme|Rail conforme|Max V33 à 4,18 s après STOP|Max V33 à 4,18 s après appui long|
|---|---:|---:|---:|---:|
|0 · référence H07|48/48|12/48|1,921 V|2,619 V|
|1 · R11 seule|48/48|24/48|0,425 V|0,632 V|
|2 · transistor sur complément MEM|48/48|45/48|0,0105 V|0,632 V|
|3 · décharge permanente 10 kΩ|48/48|47/48|0,132 V|0,357 V|
|4 · décharge permanente 1 kΩ|48/48|48/48|0,0105 V|0,0106 V|
|5 · pont réduit|48/48|48/48|0,087 V|0,281 V|

Le mode 4 dissipe près de 10,9 mW supplémentaires et augmente le risque que CHIP_PU reste au-dessus de son alimentation. Le mode 5 n’a que 19 mV environ de marge sur le critère de 0,30 V dans le pire cas couplé. Le banc couvre une nouvelle pression volontaire, une touche coincée, des rebonds, un défaut antérieur ou postérieur à la validation, un arrêt logiciel et une pression longue. Il ne simule pas la suppression puis la réapparition de SYS. Le calcul à PG ouvert et les essais de chute sont séparés pour ne pas imposer arbitrairement l’état d’une mémoire non alimentée.

## 3. Régulation et redémarrage

[72 points continus](pontH21.csv) avec dispersion de référence ±1 % et courant FB de −100, +5 et +100 nA. L’option 56/10 kΩ à 0,1 % côté bas produit 3,231 à 3,370 V. À 5,6/1 kΩ, 3,236 à 3,365 V et 494 à 506 µA. Le même montage avec R10 à 1 % abaisse le prix et donne 3,212 à 3,391 V. Les bornes de courant FB sont des essais de sensibilité.

[144 perturbations](frontH21.csv) par modèle réduit H07, pointe de 65 à 858 mA, retour de courant de 1 à 10 µs, capacités de 7 à 48 µF et trajet résistif de 80 mΩ. La plage 3 à 3,6 V au point distant est tenue dans 34, 35 et 33 cas sur 48 respectivement. Aucune statistique de rendement ou de fiabilité ne peut être extrapolée à partir de cette grille.

### Deux transitoires avec le modèle TI

[Mesures LTspice](puceH21.csv) et [relecture des formes](bilan_formes.txt) sur le [modèle fabricant adapté en P1F](../../Cyclope-P1F/Complement/TPS63802_TRANS.LIB). LTspice 26.2.1 signale un coefficient d’émission de diode faible. Les résultats restent exploratoires. Source SYS 3,32 V derrière 190 mΩ, 470 nH, capacité de sortie effective 24 µF, commande EN imposée, PG tiré par 4,7 kΩ et charge imposée de 65 à 858 mA pendant 100 µs. Aucune charge caméra réaliste, ni fermeture de boucle sur le verrou dans ce banc.

|Pont|Creux V33|Pic V33|Crête L1|Minimum SYS|PG à 2 V|
|---|---:|---:|---:|---:|---:|
|56 kΩ / 10 kΩ|3,218 V|3,419 V|1,666 A|3,106 V|439,58 µs|
|5,6 kΩ / 1 kΩ|3,219 V|3,422 V|1,668 A|3,106 V|439,56 µs|

Avec le pont réduit, SYS reste sous 3,15 V durant 90,41 µs consécutives environ. Cela reconfirme le risque [H18](../18-sys/README.md) au seuil haut du MAX811T. La réponse à ce faible dépassement du seuil doit être caractérisée. Une sortie 3,3 V correcte au convertisseur peut coexister avec l’ordre de coupure du superviseur en amont.

![Chronogramme du démarrage avec le pont réduit](demarrage.svg)

Le graphique représente une interpolation à 1 µs. Les mesures utilisent les points du RAW. [formes.py](formes.py) intègre le RC en supposant une interpolation linéaire entre points et aucune réaction de CHIP_PU sur V33. Le dernier franchissement montant de 3,135 V est un repère de calcul, sans preuve de stabilisation de toutes les alimentations de l’ESP. Sur les 50 µs suivantes, C12 à 220 nF avec 50 % de capacité effective et R14 à 9,9 kΩ donne encore 566 mV de marge sous 0,25 × V33 au démarrage depuis zéro. Les cas de reprise partiellement chargée [échouent sur une partie de la grille](DECHARGE.md). Conserver le verrouillage de défaut et qualifier un reset matériel indépendant du logiciel.

## 4. Reproduction et suite de qualification

1. Depuis H21 exécuter `python3 generer.py` pour reconstruire les six circuits couplés depuis H12. Les autres bancs sont fournis directement. Copier les douze fichiers .cir et TPS63802_TRANS.LIB dans un répertoire de travail. Utiliser le SHA-256 indiqué en [H07](../07-conversion/README.md).
2. Exécuter chaque circuit en mode batch LTspice. Conserver les journaux LF sans les chemins machine et le RAW de puceH21. Relancer `bash verifier.sh chemin/puceH21.raw` avec NumPy. Sans argument, le script réutilise les extractions du RAW déjà fournies. Le total de [812 essais LTspice](bilan.txt) comprend 288 séquences, 216 pertes, 90 essais RC, 72 calculs continus, 144 perturbations et 2 transitoires TI.
3. Relancer `python3 kicad.py` avec KiCad 9.0.8 pour les six variantes sur copies temporaires. [Rapport DRC 220 nF](reset220-drc.rpt) et [ERC correspondant](reset220-erc.rpt). Les originaux et leurs paramètres sont inchangés.
4. Capturer sur prototype SYS, SAFE, DEM, MEM, EN, V33, PG et CHIP_PU, notamment à l’arrêt forcé puis au retour USB sans relâcher la touche. Déclencher aussi une perte de cellule et un nouvel appui avant décharge complète. Avant de valider, établir les courants de retour réels, la capacité polarisée et la tenue du superviseur aux pointes radio. Les [six risques H21](AMDEC.csv) restent ouverts.
