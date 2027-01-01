# H110 · Mémoriser une demande de reset sans verrou produit

F3 F4 F7 F9 F18. GPIO12 reste en drain ouvert, avec rappel uniquement à DOVDD commuté. Tester sur copie la séparation entre ordre et RESETB physique. Comparer effacement de Q2 seul, effacement commun et décalage sur Q1. Exiger RESETB bas avant arrêt XCLK et remontée PWDN, aucune libération après un seul front parasite, deux nouveaux fronts espacés pour le démarrage, blocage sur perte de rail. Vérifier la contribution aux retours hors alimentation, le coût et les écarts avant routage. Garder les références H60 et H109 intactes.
