# H62 · Critères préalables de sélection de la régulation caméra

F2 et F3. Garder V33 depuis SYS, AXP2101, entrée de mesure amont et contrôle des tensions réellement délivrées. Vérifier les deux limites par rail aux broches du capteur en incluant la nappe. Fixer la limite basse de DOVDD à 2,700 V, AVDD à 2,600 V et DVDD à 1,425 V. Conserver 3,000 V comme limite haute de travail des deux premières voies, 1,575 V pour la dernière. La cible de conception reste 2,8 V et 1,5 V. Toute autre consigne reste comparative.
F7 et F18. Distinguer une détection statique correcte, un défaut trop rapide et un retour d’alimentation qui ne doit pas relancer la caméra. Au démarrage, interdire les commandes avant validation de la configuration et des seuils. Chiffrer avant intégration.
