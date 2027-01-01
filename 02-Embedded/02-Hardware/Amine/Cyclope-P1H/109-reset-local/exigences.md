# H109 · Maintien local de RESETB

F3 F4 F7 F9 F18. Maintenir le capteur en reset malgré la disparition de V33, sans tirage vers le 3,3 V ni verrou produit. Conserver les deux fronts H60, RESETB et PWDN en drain ouvert, la porte XCLK et la coupure ordonnée. Vérifier la continuité d’un reset déjà actif, le délai de mise en sécurité depuis la capture, le rétablissement des rails avec et sans effacement, ainsi que l’état DOVDD absent. Distinguer une perte d’autorisation de la protection électrique des GPIO. Comparer les coûts et le nombre de placements avant toute intégration.
