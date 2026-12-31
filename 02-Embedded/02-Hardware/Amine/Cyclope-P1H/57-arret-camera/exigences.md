# H57 · F3 et F7, sécurité de la caméra avant disparition du 3,3 V

Après demande d’arrêt, terminer les captures et interdire les nouvelles. Inhiber MCLK et imposer RESETB bas au plus tard avant la coupure de DVDD, maintenir PWDN haut en repli. Couper ensuite AVDD puis DOVDD. Mesurer les rails au capteur, vérifier les retours du bus et la conformité à la figure 2-6 de la fiche OV3660. Ne pas rallumer les rails après disparition du défaut sans nouvelle autorisation. Vérifier séparément le démarrage programmé et les événements indépendants du logiciel.

L’essai électrique ci-dessous commence par la perte simultanée des trois commandes d’alimentation sous sources encore valides. Distinguer le passage hors plage et la décharge sous 100 mV par rail. Ce dernier critère est une cible de banc, pas un seuil garanti du capteur. Vérifier le temps disponible après la perte de PWROK et la disparition de V33. Un maintien ou un rappel ne doit pas entretenir la caméra en aval d’un arrêt forcé.
