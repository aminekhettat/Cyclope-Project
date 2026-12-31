# H61 · Surveillance réelle des tensions et délais de démarrage

F2 et F3. Détecter chaque rail au point de charge après les interrupteurs. Garder les contrôles ADC amont. Vérifier la détection avant la limite de service à 2,7 V, 2,6 V et 1,425 V et la possibilité de démarrer aux minima en charge. Conserver la commande rapide de coupure du cœur.
F7 et F18. Lors de la perte isolée de DOVDD, empêcher toute reprise spontanée après le retour de la tension. Maintenir PWDN haut et RESETB bas avant l’autorisation. Bloquer les ordres rapprochés et la sortie de reset si PWDN ne passe pas au niveau bas. Distinguer une reprise effectivement empêchée d’un essai qui n’a jamais démarré.
