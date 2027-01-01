# H157 · Alimentation de la caméra avant autorisation vidéo

La base reste [H156 Angle](../156-distribution/Angle/Cyclope.kicad_pro), commit b6ee286. Aucun changement de schéma, de routage, de tension programmée ou de nomenclature. Ne pas alimenter le module. Le sens de la nappe et la polarité du cœur restent à vérifier selon [H117](../117-module/README.md).

## Ce que mesure le WROOM

Sur le [câblage hérité](../154-chgled/connexions.csv), GPIO2 via R35/R37 et GPIO3 via R36/R26 suivent AL1 et AL2 avant U151 et U152. Chaque pont de deux résistances de 10 kΩ divise par deux. Les trois mesures de sortie exigent une instrumentation sur TP14, TP15 et TP16. Le point de test ne prouve pas la tension après la nappe. Vérifier également au module par rapport à sa masse. Ne pas confondre GPIO14/21 du SCCB avec GPIO47/48 du bus AXP.

## Banc LTspice

[Résultats](Rails.csv), [circuit](banc.cir), [lanceur](lancer.py), [contre-calcul](lecture.py). Le [capteur OV3660, tableau 8-3 et figure 2-6](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf) donne en cœur externe et IO à 2,8 V des courants de travail de 6 mA en IO, 28 mA en analogique et 64 mA au cœur. Ce ne sont pas des maxima garantis. Le banc ajoute 18 mA de charges locales IO selon le scénario H156. Le seuil 2,70 V est la cible système du projet, plus restrictive que le minimum capteur de 1,71 V. Vérifier indépendamment les seuils de la logique et du module acheté.

Le modèle TI TLV75515P TRANS est contrôlé par empreinte. Les pentes des TPS22917 à 1 nF sont idéalisées à partir de [H98](../98-commutateurs/sequence.csv). Le modèle n’inclut ni dispersion complète du LDO, ni couplage des GPIO, ni retour réel des interrupteurs, ni saturation du power path AXP. La décharge de 150 Ω est une hypothèse. La source ALDO est imposée stable. Les chutes résistives reprennent [les ports extraits](../156-distribution/Convergence.csv), avec retour numérique commun dans la nappe. Les résistances GND sur carte restent des approximations par port. Les deux premiers essais avec avertissement de nœud flottant sont [écartés](ecartes/banc.cir). Le banc corrigé charge AV par une sonde de 10 MΩ et allonge la décharge.

| Cas | IO en charge | Analogique | Cœur min | ADC IO |
|---|---:|---:|---:|---:|
| [2,8 V, cuivre 20 °C, boucle 80 mΩ](nominal.txt) | 2,788 V | 2,784 V | 1,481 V | 1,398 V |
| [2,716 V, cuivre 70 °C, boucle 294,2 mΩ](limite.txt) | 2,695 V | 2,692 V | 1,464 V | 1,356 V |
| [Même coin, boucle 94,1 mΩ](courte.txt) | 2,703 V | 2,692 V | 1,477 V | 1,356 V |
| [U151 ouvert, consigne nominale](ouvert.txt) | zéro au mieux | voir journal | voir journal | 1,400 V |

Dans les deux cas chauds, les ADC IO simulés coïncident malgré une différence de 7,60 mV au module. Seulement 2,92 mV de réserve dans le meilleur de ces deux cas. À 1 % sur les résistances, le rapport du pont varie de 0,495 à 0,505, soit ±14 mV pour 2,8 V, avant erreur ADC. Une validation amont seule accepte potentiellement une sortie absente. La chute négative de 2,56 mV dans l’essai ouvert vient du retour commun au cœur. Cette injection de défaut force volontairement les autres rails sur des charges fictives.

Les commandes de banc à 1, 7 et 13 ms remplacent le calendrier 1/4/6 ms de [H156](../156-distribution/Camera.csv). Les seuils de montée sont franchis vers 4,99 / 10,92 / 13,39 ms au coin bas. La charge de 14 à 15 ms est électronique, sans lancement du capteur. Les coupures sont demandées à 16, 18 et 20 ms, avec moins de 4 mV résiduels au bout de 1,99 ms sur ce modèle. Ces horaires ne constituent pas une autorisation de commander en boucle ouverte.

Reproduction depuis ce dossier dans jetable.py avec `python3 lancer.py`, puis `python3 cpu.py lecture python3 lecture.py`. Le lanceur vérifie le journal de H156 et conserve les cas déjà terminés. Le [journal CPU](ChargeCPU.csv) enregistre les fenêtres de cinq secondes, les admissions à un cœur, les suspensions et les reprises.

## Séquence proposée sur banc instrumenté

[Adaptateur C++17](rails.hpp) et [33 essais synthétiques](Sequence.csv) via `bash verifier.sh` dans jetable.py. Il ne pilote pas de carte réelle. Il appelle les interfaces de [démarrage H113](../113-temporisation/depart.hpp) et [coupure H105](../105-autorisation-video/coupure.hpp). L’implémentation des mesures et des sorties physiques reste à fournir. Aucun retour aval fictif ne doit être remplacé par la consigne AXP.

1. Un nouvel ordre explicite en repos impose l’isolation, XCLK arrêté, RESETB bas, PWDN haut dès que IO est disponible, sorties vidéo inhibées et drains SCCB relâchés. Relever SYS et AL1/AL2 déjà régulés. Les trois tensions en aval doivent être inférieures à 100 mV, erreur comprise. Le mode surveillance exige une mesure récente et valide.
2. Confirmer l’amont pendant 500 µs. Demander IO par GPIO39, puis AV par GPIO40 et enfin le cœur par GPIO41. Les deux premiers intervalles font au moins 6 ms. Chaque rail doit franchir sa fenêtre avant 5 ms et y rester. La fenêtre IO du projet est de 2,70 à 3,00 V, AV de 2,60 à 3,00 V et cœur de 1,425 à 1,575 V. Les erreurs instrumentales sont déduites des deux côtés. Arrêter en cas de régression. Le délai de franchissement testé est un critère de banc plus strict que le seul temps de montée.
3. Après 5 ms de cœur stable, appeler H113 une seule fois. La figure 2-6 et la section 2.4.2 de la [fiche OV3660](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf) demandent une attente avant la libération de PWDN, puis au moins 1 ms avant RESETB haut, au moins 2 ms de XCLK et 20 ms après RESETB haut avant de configurer par SCCB. Préserver la préparation, les 32 ms de ARM38 bas et la confirmation de H113. L’interface de banc doit vérifier les événements individuellement et surveiller les tensions pendant cet appel bloquant. La durée totale seule ne suffit pas.
4. Appeler la surveillance même si les lectures s’arrêtent. Un trou supérieur à 250 µs ou une mesure invalide force l’arrêt. Cette cadence ne protège pas de surtensions brèves. En arrêt normal, interdire la capture, terminer la trame et libérer le bus. Couper ensuite selon H105, avec inhibition physique, arrêt XCLK et décharge contrôlée cœur, AV puis IO. En défaut, sauter l’attente de trame et poursuivre la coupure même en cas d’erreur. Le défaut reste mémorisé dans l’instance sans réarmement automatique.

[Tests](tests.cpp) sur hôte, mesures synthétiques toutes les 100 µs avec erreur supposée de 5 mV. Cas 0 en vidéo puis chute du cœur, 1 à 3 rail manquant, 4 chute IO, 5 SYS bas, 6 à 8 sonde ou temps invalide, 9 démarrage prématuré, 10 surtension avec incertitude, 11 marge IO insuffisante, 12 autorisation périmée, 13 perte de flux, 14 arrêt normal, 15 décharge non confirmée, 16 seuil atteint trop tard. Les seize dernières lignes injectent un échec à chaque étape H113. Codes de défaut selon l’énumération Erreur de rails.hpp. Un blocage du processeur, la conservation en mémoire non volatile et les délais physiques ne sont pas couverts par ces tests.

## Arbitrage électrique à schéma constant

[144 cas](Fenetre.csv) calculés par [fenetre.py](fenetre.py) sur H155 et H156 Angle. Reproduction par `python3 cpu.py fenetre python3 fenetre.py`. Le profil Fiche reprend les charges du capteur décrites plus haut. Acquisition et pointe reprennent les hypothèses H156. Le calcul à 70 °C cuivre superpose 95 ou 355 mA au WROOM pour isoler l’effet radio à charge caméra inchangée. Les valeurs sont des régimes forcés. La colonne VOC_min_source_V est le minimum de tension à vide issu de la recherche dichotomique pour SYS ≥ 3,20 V et ALDOIN ≥ besoin aval + 300 mV. Elle n’est pas une consigne de coupure de la cellule. Possible_statique vérifie qu’il existe une tension source suffisante jusqu’à 4,2 V pour les hypothèses indiquées, même si les colonnes de tension calculées à 3,32 V échouent.

| Hypothèse Fiche, H156, 3,32 V à vide | SYS sans TX | SYS avec TX | Tension à vide minimale sans / avec TX |
|---|---:|---:|---:|
| Cellule 140 mΩ | 3,203 V | 3,052 V | 3,317 / 3,456 V |
| Cellule 400 mΩ | 3,128 V | 2,863 V | 3,388 / 3,612 V |

Priorité à une capture en mémoire puis une émission différée sous réserve de mesurer le recouvrement réel des courants, y compris les échanges radio autonomes. Il reste seulement 3 mV sur SYS dans le premier cas. Le courant de maintien de la caméra durant TX doit aussi être vérifié. Le modèle statique ne garantit ni la cadence ni l’autonomie.

La boucle 294,2 mΩ donne une marge IO de −4,62 mV à la consigne 2,8 V avec dispersion de 3 %. Passer à 94,1 mΩ laisse +2,98 mV seulement. Le calcul reproduit le modèle LTspice au dixième de mV pour IO. Les interactions de masse non mesurées, la chute dans le réseau des auxiliaires, les transitoires et les tolérances supplémentaires peuvent annuler ce bénéfice. Le cœur est calculé séparément à 1,47 V de départ. Sur le scénario de pointe H156 et la boucle longue il manque 14,25 mV au cœur même si les ALDO sont parfaits.

L’hypothèse 2,8 V à 1 % sert à chiffrer le besoin de précision, sans preuve qu’un tri initial reste valable en température. L’hypothèse 2,9 V à 3 % monte à 2,987 V à vide et laisse seulement 13 mV sous 3 V. Aucun de ces réglages n’est retenu. Aucun seuil n’a été assoupli. Le [TXU0104](https://www.ti.com/lit/ds/symlink/txu0104.pdf) admet une plage d’alimentation plus large que la cible IO. La conformité des seuils, du [portillon XCLK](https://assets.nexperia.com/documents/data-sheet/74LVC1G08.pdf) et des autres circuits reste à établir au point de charge.

Le choix entre surveillance aval matérielle et multiplexage analogique est soumis à arbitrage. Une confirmation par les seuls points de test resterait une fonction du banc. Le circuit actuel ne peut pas exécuter le contrôle aval indépendant en usage autonome.

## Copie de routage à architecture constante

Le [projet d’essai](Essai/Cyclope.kicad_pro) porte encore le marquage H156. [cuivre.py](cuivre.py) élargit [106 tronçons complets](Segments.csv) sur les axes existants en conservant la largeur ailleurs. Les contrôles retrouvent les 166 implantations et les 319 vias, dont 68 GND et 28 V33. Aucun nouveau via, aucun gain sur le nombre. Le plan GND est identique et la différence symétrique V33 vaut 0,00000036 mm². Les [3,68 mg supplémentaires](Masse.csv) portent le scénario haut à environ 55,558 g. Aucun changement de volume, de montage ni de connecteur. Les réserves mécaniques de H156 persistent.

| Profil KiCad | H156 Angle | H157 Essai |
|---|---:|---:|
| ERC | 0 | [0](erc.json) |
| DRC initial | 107 | [107](reference.json) |
| Expérimental | 0 | [0](essai.json) |
| Jeu 0,1016 mm | 0 | [0](1016.json) |
| Jeu 0,11 mm | 32 | [32](110.json) |

Les identifiants des objets en infraction sont vérifiés dans chaque profil. Zéro connexion ouverte et zéro divergence schéma-carte. Les pistes de commande et les signaux DVP ne changent pas. Le couplage parasite au cuivre plus large reste à évaluer.

[Extraction](extraction.py) à 0,16 / 0,08 / 0,04 mm puis [comparaison](comparer.py). La première ligne de chaque fichier de Calculs donne l’empreinte du PCB. Les six réseaux et sept ports ont une dernière variation inférieure à 0,37 %. Les résistances initiales caméra sont communes à H155 et H156. [Résultats détaillés](Comparaison.csv) et [168 comparaisons de pertes par port](Pertes.csv) à courant identique.

| Trajet | Initial à 20 °C, mΩ | Essai à 20 °C, mΩ | Gain |
|---|---:|---:|---:|
| AL1 | 160,91 | 145,46 | 9,6 % |
| AL2 | 270,46 | 262,09 | 3,1 % |
| DOVDD vers J2 | 73,25 | 51,40 | 29,8 % |
| DOVDD vers traducteurs | 43,61 | 32,36 | 25,8 % |
| AVDD | 21,16 | 17,96 | 15,1 % |
| DVDD | 162,25 | 157,07 | 3,2 % |
| VIN_D | 14,80 | 8,25 | 44,3 % |

[LTspice après élargissement](Rails_bis.csv) et [72 cas statiques supplémentaires](Fenetre_bis.csv). Sur la boucle longue au coin bas, le gain de 0,60 mV en IO donne 2,69592 V, encore insuffisant. Avec la boucle courte, 2,70352 V ne couvre pas une incertitude de mesure de 5 mV. Dans la pointe H156 forcée sans TX sur boucle longue, les déficits sont de 55,94 mV en IO et 13,63 mV au cœur. Le [banc après élargissement](elargi.cir) place les charges auxiliaires au commutateur. La réduction de résistance jusqu’aux traducteurs n’est donc pas créditée au capteur. Au cœur, le modèle TI nominal ne remplace pas le contrôle au minimum garanti du LDO.

**Décision.** Garder Essai comme témoin d’optimisation et H156 Angle comme référence. Une augmentation des largeurs seule ne ferme pas la marge. Reproduction sur copie via [rejouer.sh](rejouer.sh) dans jetable.py avec l’environnement de H156. Les calculs complets sont réutilisés si leur empreinte correspond.

## Maintien des rails entre les acquisitions

[64 scénarios thermiques](Cadence.csv) à 5 images/s, calculés par [cadence.py](cadence.py) à partir du réseau H156, avec charge caméra de la fiche en acquisition, batterie maintenue à 3,70 V et cellule à 140 mΩ. La conversion utilise le même rendement de 84 %. La caméra reste alimentée entre les captures. Le maintien suppose PWDN haut, 40 µA au cœur, 20 µA sur chaque rail capteur 2,8 V, 100 µA de logique V33 et 2,5 mA sur la logique IO. Cette répartition est hypothétique. Le second scénario conserve la consommation active. La mise au repos avant TX, les délais de réveil et la conservation des registres restent à vérifier. Les phases ne se recouvrent pas. Une extinction complète par image demanderait de réintégrer les temps d’armement, d’initialisation et de réglage optique.

Le modèle linéaire calcule les températures après deux heures, puis interpole le temps TX admissible sur les trois surfaces. À 35 °C ambiants avec contact ajusté et 5 mA de repos du module, le critère exploratoire de 37,35 °C ne laisse que 7,297 ms d’émission après 15 ms de capture en maintien. Cela représente 18 241 octets à 20 Mbit/s utiles, sans réserve. La cellule atteint alors 36,91 °C. La consommation calculée de 80,9 mAh sur deux heures est conditionnelle à ce faible rapport cyclique. Le seuil plus prudent de 35,56 °C est dépassé même sans TX. À 40 ms de capture, le point de surface atteint déjà 38,19 °C sans TX. Laisser le capteur actif en permanence donne au moins 43,53 °C dans ces deux scénarios à 35 °C.

Pour dimensionner, utiliser les tailles JPEG réellement recadrées par le WROOM et le débit utile horodaté, sans extrapoler des images d’apprentissage. Mesurer l’intervalle entre réveil et première image exploitable, la puissance entre deux trames, les réveils radio imprévus, les pertes et les nouvelles transmissions. Refaire le bilan avec une marge de mesure et de fabrication. Ces résultats ne prouvent ni deux heures d’autonomie ni la sécurité du port.

## Second essai de retrait au bord sur copie temporaire

Le [relevé des obstacles](obstacles.py) et [l’essai de décalage](retrait.py) repartent de H156 Angle. Reculer de 50 µm les segments VRTC et CHGLED les plus près du bord et six vias voisins réduit de 24 à [18 les conflits](Retrait030.json) au profil 0,30 mm et 4 mil. Les raccords aux vias déplacés sont des segments exploratoires. Les 11 isolations et 7 écarts trou-cuivre incluent les passages DOVDD, BTN2, PWRON et AL1. Le jeu sous BTN3 n’est que de 0,145 mm. Ne pas retenir cet essai. À placement constant, le passage local de 0,13 mm avec 0,15 mm de jeu nécessite 5 µm de plus sous cette pastille, avant tolérances. Aucun perçage des projets conservés n’a bougé.

Pour examiner la cohérence des journaux, utiliser `python3 cpu.py audit python3 audit.py`. Le résultat compare les objets KiCad, les variantes et les valeurs des journaux. Il n’atteste aucune mesure physique.
