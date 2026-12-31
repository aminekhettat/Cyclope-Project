# 105 · Tenir deux heures en gardant la caméra disponible

**Décision** — Garder la coque lisse et mesurer le courant réel avant de sélectionner la cellule. À 35 °C, même le profil le plus économe du lot 104 dépasse la cible nominale dans au moins une des quatre conditions de dissipation. Une plus grande batterie seule ne résout pas la coupure thermique. Aucun changement de l’ESP32-S3, du capteur ni du câblage.

## Deux critères à vérifier ensemble

Le [banc LTspice](autonomie105.cir) fait varier la capacité nominale de 400 à 1 200 mAh, la résistance du pack de 120 à 400 mΩ et le surcourant de repos de 0 à 80 mA. Les cinq profils de trames reprennent les [hypothèses du lot 104](../104-ailettes/README.md). La phase d’attente peut consommer davantage si le capteur reste actif ou si la radio reste à l’écoute. Les durées de capture aux profils 0 et 1 sont optimistes.

Chaque phase tire une puissance supposée constante égale au produit de 3,7 V par le courant de référence. Pour chaque niveau de charge, on résout P = I × (U à vide − R × I), puis on pondère les trois courants par leur durée. Le chemin en série de 120 mΩ en plus de la cellule est une hypothèse globale. La courbe tension à vide en fonction de la charge est illustrative. Le modèle met 80 % de la capacité à disposition et exige SYS supérieur à 3,116 V pendant la pointe d’émission. Le minimum est lu à partir de 1 ms pour exclure le zéro numérique initial. Le démarrage électrique est étudié séparément. Après épuisement, le calcul se prolonge fictivement pour détecter les échecs. Ne pas interpréter une valeur négative de fin comme un état de charge physique.

**161 cas sur 180** passent les critères électriques à deux heures. Sur cette grille, 800 mAh est la première capacité commune à tous les profils et toutes les résistances, en ignorant l’arrêt thermique. Cela ne démontre ni les performances d’une référence de cellule ni sa compatibilité avec le logement. Les [résultats électriques](autonomie105.csv) donnent la durée valide plafonnée à 7 200 s et la [synthèse](bilan.txt) compare les capacités.

Le [calcul thermique](thermique.py) réévalue indépendamment la décharge. Les pertes de cellule sont R × moyenne des carrés du courant. Le reste de la puissance est affecté à la carte, y compris les pertes du trajet. Le réseau à cinq nœuds du lot 104 est intégré par exponentielle matricielle. Les quatre couples de convection et de résistance de support sont étudiés. Le maximum de surface sert d’indicateur de comparaison avec les seuils de la [sonde 67](../67-plages/README.md). Il ne prédit pas la lecture exacte des deux CTN. Le calcul à 2 s diffère de moins de 0,001 °C du calcul à 4 s. Cette concordance vérifie le calcul numérique, son étalonnage reste à faire.

|Ambiance|Deux heures électriques|Et surface sous 37,35 °C|Et surface sous 35,56 °C|
|---|---:|---:|---:|
|25 °C|161|111|96|
|30 °C|161|60|36|
|35 °C|161|0|0|

Ces trois dernières colonnes comptent des scénarios parmi 180. Les deux seuils représentent respectivement la coupure nominale et un extrême à sec. Les scénarios ont le même poids sans constituer une distribution de probabilité. Voir le [détail par configuration](couplage.csv) et le [contrôle de convergence](thermique.txt). Les températures sont laissées vides si le pack ne tient pas deux heures. Sans excès de consommation au repos, la limite d’ambiance modélisée sous le seuil nominal va de 34,72 à 34,75 °C au profil 0 et de 30,31 à 30,40 °C au profil 2.

## Mesurer les temps sans broche supplémentaire

Le [générateur du programme](compiler.py) reprend en mémoire le montage du [lot 74](../74-vigilance/README.md) et la version logicielle 756007d9. Le démarrage reste bloqué par banc69 à false pour l’essai sur ordinateur. La compilation ne programme aucune carte. Le contrôle de fraîcheur et le signal de vie sur GPIO38 restent présents. Les cartes [principale](../90-fronts/KiCad/Marge/Principal.kicad_pro) et [verrou](../90-fronts/KiCad/Protege.kicad_pro) passent les ERC et DRC avec parité. La [relecture des connexions](controle.txt) suit les 16 signaux caméra, les résistances série, le départ de surveillance et les points d’alimentation.

Le [code de chronométrage](chrono.h) ajoute au flux multipart HTTPS un en-tête X-Banc-Prev. La trame suivante transporte le bilan de la précédente, car la fin de son envoi n’est connue qu’après le dernier appel réseau. La première trame n’a donc pas de bilan et le dernier bilan reste absent à la déconnexion. Les sept champs séparés par des virgules donnent le numéro, le début du cycle, la date de capture fournie par le pilote, le retour du tampon, la fin du recadrage avec réencodage, la fin des appels d’envoi avec libération du JPEG et la taille en octets. L’horloge est locale à l’ESP et les dates sont en microsecondes.

1. Sauvegarder uniquement les lignes X-Banc-Prev d’une connexion à la fois sur le récepteur de banc. Écarter une trace comportant des pertes ou des numéros répétés. Le programme refuse de les agréger.
2. Rejouer l’[exemple synthétique](exemple.txt) avec `python3 lire.py exemple.txt sortie.csv`. Le fichier de sortie doit être nouveau. Les [statistiques attendues](exemple-resultat.txt) testent l’outil et ne constituent aucune mesure sur cible.
3. Corréler sur la même durée les mesures de tension et de courant sur émulateur au connecteur J3, les deux CTN et les images effectivement reçues. Pour la synchronisation fine, aligner les horloges par un événement indépendant observé aux deux extrémités. Le capteur peut exposer pendant un autre traitement. L’attente du tampon ne mesure donc pas le temps d’exposition et la fin d’un envoi local ne mesure pas l’arrivée au téléphone. Les en-têtes ajoutent eux-mêmes quelques octets par image.
4. Relever les trames utiles sur deux heures, les délais de bout en bout et le courant entre images. Vérifier les deux orientations sur mannequin instrumenté et la coupure autonome avec CPU figé. Ne pas court-circuiter les protections pour prolonger la mesure.

## Reproduire les contrôles

Depuis ce dossier, lancer LTspice 26.2.1 en mode batch sur autonomie105.cir puis `bash verifier.sh` avec KiCad 9, Python, NumPy, SciPy et g++. Le journal est fourni. Le contrôle C++ vérifie la première trame, le format, la taille et la chronologie. Pour la compilation complète, utiliser `python3 compiler.py` depuis le dépôt avec l’historique logiciel et Arduino ESP32 4.0.0 du lot 74. L’archive seule ne contient pas la branche logicielle. La [compilation](compilation.txt) occupe 41 % de la partition d’application et signale deux avertissements hérités, une redéfinition de HTTP_ANY et un commentaire sur plusieurs lignes.
