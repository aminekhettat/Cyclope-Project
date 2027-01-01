# H110 · Mémoriser le reset caméra par GPIO12

**Résultat.** L’effacement commun des deux bascules élimine la libération de RESETB au premier front parasite après un arrêt complet dans les huit cas testés. Un front parasite entre les deux ordres normaux reste dangereux. Un cas de démarrage est même accepté à tort par le banc logiciel. Conserver cette architecture pour comparaison uniquement. Aucun routage produit.

[Exigences](exigences.md) · [AMDEC](AMDEC.csv) · [Projection KiCad](DVP.pdf) · [Contrôles LTspice](verification.txt) · [Tests C++](essais.txt)

## 1. Répartition matérielle et logicielle

Sur CYCLOPE_GEN3_HW, séparer GPIO12 du RESETB physique. Conserver le rappel de 1,5 kΩ vers DOVDD sur RESETB et la commande de grille [H109](../109-reset-local/README.md). Ajouter un rappel de 4,7 kΩ à DOVDD sur GPIO12, toujours en drain ouvert. Il s’agit d’un cinquième rappel dans cette variante. GPIO12 bas demande le reset. Le transistor Q601 impose le niveau physique à la caméra et aux OE vidéo. La lecture GPIO12 ne confirme donc plus RESETB.

U110 [SN74LVC1G97](https://www.ti.com/lit/ds/symlink/sn74lvc1g97.pdf) sous V33 combine EN_CORE et GPIO12. La table 7-1 donne Y = A ET C pour B relié à la masse. Relier Y aux deux CLR actifs bas de U601 [SN74HCS74](https://www.ti.com/lit/ds/symlink/sn74hcs74.pdf). Conserver le chaînage D1 haut et D2 sur Q1. Les entrées Schmitt de U110 acceptent les fronts lents. La fiche de U601 spécifie 11 ns au minimum sur CLR bas et 7 ns de préparation avant horloge à 2 V. Les seuils de travail du modèle à 3,3 V restent hypothétiques.

Sur CYCLOPE_GEN3_ESP32CAMSW, la variante exige de libérer GPIO12 **avant le premier front**, après stabilisation des rails. Le conserver bas depuis le début de l’arrêt jusqu’à la prochaine autorisation. Ne pas appliquer ce changement au témoin H60. Vérifier l’état physique de RUN, PWDN et RESETB et la présence de XCLK. Les moyens de mesure embarqués correspondants restent à définir.

## 2. Essais de mémorisation

[24 séquences](sequences.csv) à temps comprimés. Les deux chiffres indiquent RUN puis RESETB, 1 signifiant haut. À 100 et 110 µs, deux fronts donnent 10 puis 11. À 120 µs, le drain GPIO12 est activé pour 0,1, 1, 25 ou 100 µs, puis relâché pour simuler sa perte. Un front parasite arrive à 235 µs. EN_CORE reste haut. Les fronts suivants à 330 et 340 µs montrent si un front précédent a été mémorisé. Le modèle prend deux coins de charge, tension et seuil. Une commande de reset maintenue à zéro ou une coupure du cœur n’appartient pas à ce scénario de perte de commande.

|Effacement|RESETB haut après parasite|Conclusion|
|---|---:|---|
|Q2 seule|8/8|RUN était encore armé|
|Q2 et Q1 retardée par 10 kΩ et 4,7 nF|6/8|La décharge est insuffisante pour les ordres courts|
|Q1 et Q2 ensemble|0/8|RUN repasse haut dans 8/8 cas et le front suivant libère RESETB|

RESETB passe sous 0,4 V en 44 à 68 ns dans ce modèle fonctionnel. La sortie de la bascule est retardée de 40 ns et le commutateur remplace la chaîne NAND et MOS de H109. LTspice fixe à 1 ns la transition des sorties logiques qui commandent les interrupteurs. Ces résultats ne bornent pas le délai physique.

## 3. Arrêt de RUN et de XCLK

[24 essais sans prise intermédiaire](sortie.csv). L’effacement simultané fait tomber RUN trop tôt pour garantir l’ordre des sorties. Un seul réseau RC sur la grille de PWDN et la permission de XCLK peut inverser la séquence. Avec 4,7 kΩ et 4,7 nF en panne forcée au coin 1, PWDN atteint 80 % à 30,83 µs, la permission tombe à 34,35 µs.

[36 essais avec prise](prise.csv). Remplacer U161 par une seconde SN74LVC1G97 sous DOVDD. RUN passe par R602 vers CLK_OK puis R111 de 4,7 kΩ vers la grille PWDN. C111 de 4,7 nF à la masse termine le réseau. CLK_OK commande la porte XCLK. Une source haute sert à mesurer l’ouverture de la porte, sans représenter les cycles de l’horloge. Les six coins de chaque essai combinent deux jeux de paramètres et trois seuils de descente. Le premier niveau est CLK_OK coupé, le second est PWDN à 80 % du rail.

|R602|Arrêt normal, intervalle minimal|Arrêt forcé, intervalle minimal|
|---|---:|---:|
|4,7 kΩ|2,134 µs|7,105 µs|
|10 kΩ|2,138 µs|−10,866 µs|

En fonctionnement normal, le banc impose GPIO11 bas à 5 µs et libère GPIO13 à 7 µs. En panne, les deux commandes sont figées. Le résultat positif ne démontre pas à lui seul la chronologie de démarrage, ni l’ordre au seuil bas de PWDN. En cas de remontée de RUN après 1 µs, les douze cas avec parasite rouvrent la permission et remettent PWDN bas si les commandes sont figées. Il manque donc une inhibition indépendante.

[42 essais de dernière impulsion à 24 MHz](xclk.csv). Pilote de 25 Ω, R32 de 22 Ω, nappe équivalente 50 Ω et 226 ps, charge de 15 ou 30 pF. À 15 pF sans asymétrie, fermer la porte après 1 ns laisse 0,22 ns au-dessus de 1,96 V contre 20,25 ns pour une impulsion complète. Les décalages ±6,3 ns explorent la sensibilité aux retards, sans garantie de dissymétrie réelle. Les tableaux TI à 2,5 V ±0,2 et 3,3 V ±0,3 ne spécifient pas directement 2,8 V. La solution doit arrêter GPIO11 à zéro et traiter séparément la coupure en panne.

## 4. Contre-exemple logiciel

Le [prototype C++](depart.hpp) impose les étapes de H60 adaptées à l’effacement commun, consomme une autorisation à usage unique et appelle la coupure H105 en cas de défaut. [Le banc](essais.cpp) combine 17 possibilités d’échec de commande, 17 positions de parasite et 33 positions de perte de validité des rails, absence incluse. Sur 9 537 scénarios, 1 020 libèrent le reset avant le deuxième ordre autorisé. Huit scénarios renvoient prêt, dont le cas parasite 12. Celui-ci injecte un front **après le dernier contrôle de l’état 10 et juste avant la commande du second front**. Le contrôle final retrouve 11 sans pouvoir détecter cette avance. Un contrôle logiciel ponctuel ne suffit pas.

Les méthodes matérielles sont simulées, la coupure est supposée réussir dans ce banc et les lectures de bascules sont idéales. Le prototype compile pour Xtensa ESP32-S3 (339 octets de texte hors implémentation matérielle). Ne pas le déployer. Le prochain essai doit séparer les deux autorisations matérielles de façon à rendre un front supplémentaire sur GPIO38 inopérant pendant l’attente.

## 5. Coût et limites

[Relevé JLCPCB](catalogue.csv) de disponibilité, prix unitaires par référence. [Projection KiCad](kicad.txt) de huit placements sur quatre codes, 0,1368 à 0,2717 USD hors pose, rectangle de 72,36 mm² incluant les espaces. Elle comprend U161, son découplage et R602 déjà comptés dans le principe H60. Les cinq ajouts face au montage H109 sont U110, C110, R110, R111 et C111. Les remplacements de U161 et R602 imposent de recalculer la BOM complète avant intégration. Le prix du bloc ne comprend pas U601, Q601 ni H109. Les deux circuits logiques sont en SOT-23-6, les six passifs en 0402 et 0603.

Le premier placement présentait deux chevauchements de courtyards. Décaler C111 de 0,75 mm les corrige. ERC, géométrie à 0,15 et 0,20 mm et parité passent sur la projection à quatre couches. Treize connexions restent à router. J0 représente les interfaces du banc.

V33 absent, pour DOVDD de 2,884 V, 4 653 Ω et un écrêtage supposé à 0,3 V, R110 peut encore injecter 0,555 mA dans GPIO12. La résistance ne constitue pas un isolement. C111 peut également renvoyer du courant vers RUN par les deux résistances. Vérifier la décharge hors tension, les charges et les retours des autres lignes. Aucun risque de l’AMDEC n’est clôturé par ces essais.

## Rejeu

Avec Python 3, lancer banc.py, sortie.py, prise.py et horloge.py, puis les quatre fichiers .cir sous LTspice 26.2.1 en mode batch. Exécuter `python3 -B controle.py` et comparer à verification.txt. Modèles comportementaux à 27 °C sans macro-modèle constructeur. Les bancs sont séparés et ne remplacent pas une simulation complète des pertes de rails. Exécuter `bash test.sh` avec g++, xtensa-esp32s3-elf-g++ et xtensa-esp32s3-elf-size dans PATH, puis `python3 -B kicad.py` avec KiCad 9 dans une copie.
