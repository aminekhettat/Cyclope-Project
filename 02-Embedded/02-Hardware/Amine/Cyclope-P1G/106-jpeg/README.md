# 106 · Recadrage JPEG sur l’ESP32-S3

**Décision de revue** — Tester cette variante face au [témoin 105](../105-chronometrage/README.md) sur les mêmes images du module réel. Vérifier en priorité la structure du JPEG reçu, le débit et la consommation. La caméra, son horloge, la définition d’entrée, les GPIO et les cartes restent inchangés.

## Pourquoi travailler sur les coefficients ?

La [documentation du composant Espressif](https://components.espressif.com/components/espressif/esp_new_jpeg/versions/1.0.2/readme) indique le recadrage par multiples de huit. Elle ne suffit pas à démontrer le centrage exact ni la durée sur la configuration Cyclope. Le [prototype C++](carre.h) conserve explicitement les colonnes 192 à 831 et les lignes 64 à 703 d’une image 1 024 × 768. Ces limites correspondent à des groupes entiers de blocs JPEG, y compris avec un sous-échantillonnage 4:2:0.

1. Lire les tables et les dimensions avant de commencer. Refuser les formats hors périmètre.
2. Parcourir les groupes de blocs, même hors du carré, pour conserver la référence de luminance et de chrominance de chaque composante.
3. Garder les coefficients de la zone sélectionnée. Le coefficient continu est transmis en différence avec le précédent bloc de même composante. Recalculer cette différence pour la séquence de sortie. Conserver les codes des autres coefficients et leurs amplitudes.
4. Mettre à jour la définition, rétablir les octets d’échappement et terminer l’image. Les segments de commentaire et de métadonnées sont omis.

Le [générateur du programme](compiler.py) remplace uniquement le traitement de l’image dans le banc 105. Il conserve son chronométrage et le contrôle de fraîcheur. Une entrée non prise en charge est rejetée. Les JPEG acceptés doivent être séquentiels à une seule passe, trois composantes numérotées 1 à 3, tables de Huffman 0 ou 1, sans intervalle de redémarrage, sans octets après la fin et avec les dimensions attendues. La sortie garde la quantification du capteur. Un codage optimisé dont la table ne permet pas de représenter la nouvelle différence continue peut échouer. L’ESP32-S3 reste bloqué au démarrage dans cette compilation d’étude. Aucun flash réalisé.

## Résultats sur ordinateur

Le [test indépendant](test.cpp) utilise libjpeg-turbo pour produire trois motifs déterministes, trois niveaux de qualité et trois sous-échantillonnages. Il relit les tables, les coefficients et les pixels après recadrage. Le témoin de volume réencode la zone RGB ramenée à la précision RGB565 en qualité 60 et 4:2:0 avec libjpeg. Ce témoin approxime l’encodeur Espressif.

|Mesure|Résultat|
|---|---|
|[27 comparaisons](comparaison.csv)|23 961 600 coefficients contrôlés, zéro différence et quantification identique|
|Comparaison RVB|Aucune différence à l’intérieur du carré de 638 × 638. Jusqu’à 2 556 pixels différents sur le périmètre et 112 niveaux sur un canal|
|Robustesse sur le jeu d’essai|Rejet des entrées tronquées, sorties trop courtes, largeur 800, mode progressif et marqueurs de redémarrage. Vérifications mémoire ASan et UBSan|
|Espace temporaire demandé par image|78 100 à 819 200 octets pour la sortie, contre 1 638 400 octets pour la zone de travail du lot 69. Le tampon caméra est distinct|
|Transmission|20 311 à 766 025 octets. 15 images sur 27 plus volumineuses que le témoin|
|[Compilation ESP32-S3](compilation.txt)|1 197 456 octets de programme, soit 103 312 de moins que le lot 105. Deux avertissements hérités sur HTTP_ANY et un commentaire multiligne|

Les différences de bord après interpolation des couleurs sont cohérentes avec la perte des voisins extérieurs au carré. Ces résultats ne garantissent pas la précision de YOLO. Tester des objets en bord de champ et le décodeur du téléphone. La mesure de mémoire exclut la pile et les allocations des autres tâches.

## Charge électrique et débit

Les [324 cas LTspice](flux106.csv) injectent les tailles du test dans le modèle de [coque lisse 104](../104-ailettes/README.md). Chaque image est répétée pendant deux heures pour explorer l’effet de sa taille. Le test suppose un débit utile constant, 384 octets supplémentaires par image, 200 mA pendant la capture et le traitement, 320 mA en émission et 20 mA entre images. Le mode 0 suppose 120 ms pour le témoin. Les modes 1 et 2 explorent 40 et 15 ms pour la variante. **Ces durées ne sont pas mesurées sur cible.** La protection thermique est exclue du calcul afin de mettre en évidence les cas qui exigeraient une coupure.

|Débit et hypothèse|5 images/s sur 27|Dont sous 37,35 °C à 30 °C ambiants|
|---|---:|---:|
|2 Mbit/s, témoin 120 ms|0|0|
|2 Mbit/s, variante 40 ms|13|0|
|10 Mbit/s, témoin 120 ms|18|0|
|10 Mbit/s, variante 40 ms|21|11|
|10 Mbit/s, variante 15 ms|21|15|

À 35 °C aucun couple de cadence et de température ne passe. À 10 Mbit/s et 40 ms, trois images dépassent déjà 350 ms de traitement et transfert dans le modèle. Vérifier l’âge côté récepteur et interrompre les alertes sur image périmée. Le modèle ne simule ni TLS en détail, ni les retransmissions, ni la perte de connexion. Il ne valide pas le Bluetooth LE. Voir la [synthèse](bilan.txt).

## Procédure de vérification

- Depuis ce dossier, lancer `bash verifier.sh` avec KiCad 9, Python 3, g++ et les en-têtes libjpeg-turbo 2.1.5. Le script régénère le jeu de tests et vérifie que le circuit reste identique avant de lire son journal. Pour recalculer la simulation, lancer LTspice 26.2.1 en mode batch sur [flux106.cir](flux106.cir) puis `python3 bilan.py >bilan.txt`. Les fichiers .rpt et le [contrôle de correspondance](controle.txt) concernent la carte principale et le verrou 90.
- Pour la compilation croisée, utiliser `python3 compiler.py` dans le dépôt complet avec la branche logicielle historique et Arduino ESP32 4.0.0. Reprendre le protocole de chronométrage du lot 105. Vérifier avec les sorties natives de chaque module et les changements de luminosité. Une succession de rejets peut entraîner la coupure de surveillance. Conserver le témoin pour revenir à une configuration caractérisée.
- Mesurer le courant à la batterie, le temps entre images utiles, les délais de transmission et l’âge à l’application. Rejouer les cas de perte réseau et de répétition d’images. IN59 et C6 restent ouverts jusqu’aux essais de bout en bout.
