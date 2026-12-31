# F3, F4 et F7 · Asservir le signal de vie au service rendu

**Pour le banc uniquement.** Le programme d’essai relie le [recadrage 69](../69-cadrage/README.md), les [commandes 70](../70-sequence/README.md) et le [chien de garde 73](../73-veille/README.md). La compilation inhibe setup et loop. Aucun téléversement. La séquence des rails reste hypothétique et doit être qualifiée avant raccordement du capteur.

## Montage réversible

La [carte principale Marge 72](../72-reset/KiCad/Marge/Principal.kicad_pro) expose GPIO38 sur TP21. Sur banc, prendre ce signal pour J3 du [circuit de surveillance](../73-veille/KiCad/Veille.kicad_pro). Conserver le 3,3 V commuté en J1, la masse commune en J2 et le retour MR_N en J4. Les pastilles de test exigent une fixation provisoire contrôlée. Aucune modification du cuivre. GPIO40 reste libre. Réserver GPIO38 aux impulsions pendant le test, car un clignotement indépendant masquerait une panne. La LED D9 reste une charge et peut émettre de brefs éclats.

[Contrôle KiCad](verifier.py) des deux netlists, de R23 et R1, de la broche 31 de U4 et des liaisons de test. Zéro violation sur la [carte principale](Principal-drc.rpt) et le [banc](Veille-drc.rpt), ERC, connectivité et parité compris dans le protocole. Les raccordements entre cartes restent à vérifier physiquement.

Le [modèle électrique de TP21](led74.cir) fait varier V33, la résistance du pilote, la tension de diode, les fuites vers le niveau opposé et la capacité du fil. Les [72 essais](led74.csv) passent les seuils de 0,3 et 0,7 fois V33 aux instants contrôlés. Marge minimale de 455 mV et courant de plateau maximal de 5,98 mA. Le modèle de diode est linéarisé et le pilote équivalent vaut 50 ou 100 Ω. Relever les fronts réels et les courants de pointe. Les essais ne couvrent pas les états de démarrage en haute impédance.

## Quand autoriser une impulsion ?

La [logique C++](vigilance.h) et son [adaptation ESP32-S3](adaptation.h) utilisent un compteur de temps en microsecondes. Les chiffres ci-dessous sont des hypothèses de banc et ne fixent pas la spécification de latence.

- Avant la première connexion et entre deux flux, la boucle vérifie U401 et FAULT_N. L’absence de téléphone seule ne déclenche pas la coupure. La caméra reste alimentée dans cette expérience.
- Pendant le flux HTTPS, la boucle autorise une impulsion de 1 ms au plus toutes les 200 ms. Elle arrête les impulsions après 650 ms sans envoi confirmé. L’état est protégé entre la tâche HTTPS et la boucle Arduino. Aucun PWM libre.
- Une image antérieure à l’ouverture, répétée, future ou vieille de plus de 350 ms est ignorée avant l’envoi. L’envoi complet doit encore satisfaire les contrôles de temps. Un échec de fraîcheur après envoi verrouille le défaut. Une erreur de transport signalée ferme le flux et rend possible une nouvelle connexion.
- En cas de défaut mémorisé, la boucle commande aussi GPIO39 bas. Si cette boucle gèle, les fronts cessent sans avoir besoin du bus I²C. Un défaut de U401 ne peut pas être effacé par la réception d’une nouvelle image.

Le flux d’essai est uniquement HTTPS. Les en-têtes de chaque partie JPEG portent X-Session, X-Sequence et X-Capture-Us. Ce dernier reprend le temps du premier tampon DMA selon esp_camera.h, à comparer à esp_timer sur cible. Le numéro de session est un identifiant de démarrage sur 32 bits. Une écriture réseau réussie ne confirme ni la réception ni la détection YOLO. Le récepteur devra invalider les images après déconnexion, recaler les horloges, contrôler l’ordre et rejeter une image trop ancienne avant annonce. La branche AndroidVision examinée à 65ef4e9 utilise CameraX dans VisionLab. La réception de ce flux n’y a pas été démontrée.

## Résultats de bout en bout sur modèles

Le [test hôte](test.cpp) injecte des événements dans la même logique C++ que la compilation. Il vérifie aussi la réouverture et le passage au-delà de 32 bits de temps. Les [940 observations](traces.csv) déterminent les impulsions du [modèle LTspice](traces74.cir), avec trois coins du verrou et trois délais du chien de garde. Les scénarios partagent un démarrage imposé et un contrôle logiciel toutes les 50 ms. Les résultats décrivent EN entre 6,95 et 8 s, avec insertion et retrait USB.

|Cas|Stimulation|Résultat|
|---|---|---|
|0 et 1|Flux valide à 5 Hz ou attente sans client|18 maintiens en marche|
|2|Envoi figé sans retour|9 arrêts|
|3 et 4|Erreur d’alimentation signalée ou boucle figée|18 arrêts|
|5|Nouvelle présentation du même horodatage|9 arrêts|
|6|Fermeture de connexion signalée|9 maintiens en attente|
|7|Injection externe de fronts malgré le gel|9 maintiens indésirables|
|8 et 9|Image expirée après envoi ou captures anciennes répétées|18 arrêts|

[Journal du verrou](traces74.log) · [Mesures](traces74.csv) · [Journal électrique](led74.log) · [Synthèse](bilan.txt)

**IN30 reste ouvert.** Un court-circuit vers un signal périodique trompe le détecteur de transitions. L’attente sans client ne teste pas le bon fonctionnement du serveur HTTPS. Une capture gelée dont seul l’horodatage change peut aussi échapper au contrôle. Vérifier ces cas, le délai de démarrage inférieur à 1,12 s, le déclenchement sous charge radio et l’annonce de perte côté téléphone avant validation.

## Reproduction et partitions

Lancer bash verifier.sh puis bash tester.sh. Rejouer traces74.cir et led74.cir dans LTspice et lancer python3 bilan.py. Pour les deux compilations, exécuter python3 compiler.py puis python3 compiler.py --double depuis le dépôt contenant la révision ESP32 756007d. Le [générateur](compiler.py) réutilise le profil Marge et les fichiers du logiciel dans un répertoire temporaire. Arduino ESP32 4.0.0 utilise ici le contrôleur 1 pour SCCB et Wire sur le contrôleur 0 pour U401. La compilation vérifie la sélection du contrôleur SCCB.

|Profil N16R8|Application compilée|Limite par application|Marge|
|---|---:|---:|---:|
|[Actuel](compilation.txt)|1 300 372 octets|1 310 720|10 348|
|[Deux emplacements de 3 Mio](double.txt)|1 300 404 octets|3 145 728|1 845 324|

Le profil Arduino app3M_fat9M_16MB prévoit deux emplacements applicatifs et une zone FAT. Il donne de la place aux fonctions restantes sur le même module. Le changement de partition peut détruire les données existantes. Aucune migration appliquée. Les deux compilations conservent les avertissements HTTP_ANY et commentaire multiligne du logiciel de référence. L’occupation statique ne prédit pas la mémoire disponible pendant une session TLS et le décodage.
